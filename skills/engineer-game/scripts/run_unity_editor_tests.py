#!/usr/bin/env python3
"""Run selected Unity PlayMode tests and preserve the verdict and raw artifacts."""

import argparse
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone


def read_results(path, expected):
    root = ET.parse(path).getroot()
    if root.tag != "test-run":
        raise ValueError("expected Unity NUnit test-run XML")
    cases = root.findall(".//test-case")
    names = [case.get("fullname") for case in cases]
    if len(names) != len(expected) or set(names) != set(expected):
        raise ValueError(f"expected {expected}, got {names}")

    results = {}
    for case in cases:
        message = case.findtext("failure/message", "")
        kinds = sorted(set(re.findall(
            r"AGDS_(DRIVER|PRODUCT|CLEANUP|CANCELLED):", message
        )))
        results[case.get("fullname")] = {
            "result": case.get("result"),
            "failure_kinds": kinds,
            "message": message,
        }
    return root.get("result"), results


def run(args, directory):
    log = directory / "editor.log"
    xml = directory / "results.xml"
    cancel = directory / "cancel.request"
    editor = args.editor.resolve()
    project = args.project.resolve()
    command = [
        str(editor), "-batchmode", "-projectPath", str(project),
        "-runTests", "-testPlatform", "PlayMode",
        "-testFilter", ";".join("^" + re.escape(name) + "$" for name in args.test),
        "-testResults", str(xml), "-logFile", str(log),
    ]
    if not args.graphics:
        command.append("-nographics")
    receipt = {
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "revision": args.revision,
        "host": platform.platform(),
        "project_version": (project / "ProjectSettings/ProjectVersion.txt").read_text().strip(),
        "command": command,
        "timeout_seconds": args.timeout,
        "cancel_grace_seconds": args.grace,
        "attempts": 1,
    }
    env = dict(os.environ, AGDS_EDITOR_CANCEL_FILE=str(cancel),
               AGDS_EDITOR_EVIDENCE_DIR=str(directory))
    stop_reason = None
    with (directory / "process.log").open("wb") as output:
        try:
            # Isolate console Ctrl+C from the owned Editor so the driver can unwind.
            flags = subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0
            with subprocess.Popen(
                command, env=env, stdout=output, stderr=subprocess.STDOUT,
                creationflags=flags, start_new_session=os.name != "nt",
            ) as editor_process:
                forced = False
                try:
                    deadline = time.monotonic() + args.timeout
                    while editor_process.poll() is None:
                        if cancel.exists():
                            stop_reason = "cancel requested"
                            break
                        if time.monotonic() >= deadline:
                            stop_reason = "deadline expired"
                            break
                        time.sleep(0.2)
                except KeyboardInterrupt:
                    stop_reason = "cancel requested at launcher"
                finally:
                    if editor_process.poll() is None:
                        try:
                            cancel.touch()
                            editor_process.wait(timeout=args.grace)
                        except (subprocess.TimeoutExpired, OSError, KeyboardInterrupt):
                            forced = True
                            editor_process.kill()
                            editor_process.wait()
                    receipt.update(exit_code=editor_process.returncode,
                                   editor_pid=editor_process.pid, editor_exited=True,
                                   forced_exit=forced)
        except OSError as error:
            receipt.update(status="Not Run", reason=str(error))
            return receipt

    try:
        suite, cases = read_results(xml, args.test)
        receipt["nunit_suite"] = suite
        receipt["cases"] = cases
    except (ET.ParseError, OSError, ValueError) as error:
        receipt["xml_error"] = str(error)
        suite, cases = None, {}
    results = {case["result"] for case in cases.values()}
    exit_code = receipt["exit_code"]
    # A cooperative test can consume the request and exit between polling ticks.
    if stop_reason is None and cancel.exists():
        stop_reason = "cancel requested"
    if stop_reason:
        receipt.update(status="Inconclusive", reason=stop_reason)
    elif results == {"Passed"} and suite == "Passed" and exit_code == 0:
        receipt.update(status="Pass")
    elif (suite in {"Failed", "Failed(Child)"} and "Failed" in results
          and results <= {"Passed", "Failed"} and exit_code == 2):
        receipt.update(status="Fail")
    elif cases and results <= {"Skipped", "Inconclusive"}:
        receipt.update(status="Not Run" if results == {"Skipped"} else "Inconclusive",
                       reason="no assertion verdict")
    else:
        receipt.update(status="Inconclusive", reason="incomplete or inconsistent editor result")
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--editor", type=Path, required=True)
    parser.add_argument("--isolated-project", dest="project", type=Path, required=True,
                        help="dedicated disposable Unity checkout approved for this attempt")
    parser.add_argument("--evidence", type=Path, required=True, help="new attempt directory")
    parser.add_argument("--revision", required=True, help="project commit or source manifest hash")
    parser.add_argument("--test", required=True, action="append", help="exact NUnit fullname")
    parser.add_argument("--timeout", type=int, default=240)
    parser.add_argument("--grace", type=int, default=15)
    parser.add_argument("--graphics", action="store_true", help="enable rendering if required")
    args = parser.parse_args()
    if args.timeout < 1 or args.grace < 1 or len(args.test) != len(set(args.test)):
        parser.error("timeouts must be positive and test names unique")
    project = args.project.resolve()
    directory = args.evidence.resolve()
    if project == directory or project in directory.parents:
        parser.error("keep evidence outside the isolated Unity project")
    directory.mkdir(parents=True, exist_ok=False)
    if not args.editor.is_file() or not (project / "ProjectSettings/ProjectVersion.txt").is_file():
        receipt = {"status": "Not Run", "reason": "missing Unity executable or project version"}
    elif (project / "Temp/UnityLockfile").exists():
        receipt = {"status": "Not Run", "reason": "isolated project has an editor lock"}
    else:
        receipt = run(args, directory)
    receipt["finished_utc"] = datetime.now(timezone.utc).isoformat()
    result = json.dumps(receipt, indent=2)
    (directory / "attempt.json").write_text(result + "\n", encoding="utf-8")
    print(result)
    return {"Pass": 0, "Fail": 2, "Not Run": 3, "Inconclusive": 4}[receipt["status"]]


if __name__ == "__main__":
    sys.exit(main())
