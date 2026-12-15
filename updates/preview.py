"""Optional Windows launcher for the AGDS Codex public preview. Python 3.11+."""
import argparse
import hashlib
import json
import msvcrt
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
from contextlib import contextmanager

import preview_release

MARKET = "agds-bzx-preview"
PLUGIN = "agds-preview"
KEY = f"{PLUGIN}@{MARKET}"
MODES = ("auto", "notify", "locked")
HOME = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").resolve()
ROOT = HOME / "agds-preview-updates"
STATE = ROOT / "settings.json"
PENDING = ROOT / "pending.json"
INDEX = ROOT / ".agents/plugins/marketplace.json"
BASE = Path(__file__).resolve().parents[1]


def number(version):
    if not re.fullmatch(r"0\.1\.0-preview\.[1-9][0-9]*", version):
        raise ValueError("版本不属于 Codex 公开预览系列")
    return int(version.split(".")[-1])


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf8", dir=path.parent, delete=False) as tmp:
        json.dump(data, tmp, ensure_ascii=False, indent=2)
    os.replace(tmp.name, path)


@contextmanager
def exclusive():
    ROOT.mkdir(parents=True, exist_ok=True)
    with (ROOT / "update.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        yield  # The file closes and releases the lock even on failure.


def busy():
    # Only look at image names. Do not contact the app, read tasks or kill processes.
    tasklist = Path(os.environ["SystemRoot"]) / "System32/tasklist.exe"
    result = subprocess.run([tasklist, "/FO", "CSV", "/NH"], capture_output=True,
                            check=True, timeout=12, creationflags=subprocess.CREATE_NO_WINDOW)
    names = [line.split(b'",', 1)[0].strip(b'"').lower() for line in result.stdout.splitlines()]
    return b"tasklist.exe" not in names or any(n.startswith(b"codex") for n in names)


def idle():
    if busy():
        raise RuntimeError("检测到 Codex 进程或无法确认空闲。请完全退出 Codex 后再试。")


def codex():
    exe = shutil.which("codex.exe", path=os.environ.get("PATH", ""))
    if not exe:
        raise RuntimeError("请先将 Codex CLI 的 codex.exe 加入 PATH。")
    return exe


def cli(*args):
    result = subprocess.run([codex(), "plugin", *args, "--json"], cwd=ROOT, timeout=60,
                            check=True, capture_output=True, encoding="utf8")
    return json.loads(result.stdout)


def marketplace_roots():
    return [Path(m["root"]).resolve() for m in cli("marketplace", "list")["marketplaces"]
            if m["name"] == MARKET]


def folder(version):
    number(version)
    return ROOT / "versions" / version


def catalog(version):
    return {"name": MARKET, "plugins": [{
        "name": PLUGIN, "source": {"source": "local", "path": "./versions/" + version},
        "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
        "category": "Productivity"}]}


def digest(directory):
    h = hashlib.sha256()
    for file in sorted(directory.rglob("*")):
        if file.is_symlink():
            raise ValueError("安装来源含符号链接")
        if file.is_file() and "__pycache__" not in file.parts:
            h.update(file.relative_to(directory).as_posix().encode() + b"\0")
            h.update(hashlib.sha256(file.read_bytes()).digest())
    return h.hexdigest()


def verify(state):
    version = state["active"]
    location = folder(version)
    if marketplace_roots() != [ROOT] or read(INDEX) != catalog(version):
        raise RuntimeError("公开版市场已被替换或修改，停止更新。")
    items = cli("list", "--marketplace", MARKET)["installed"]
    if len(items) != 1:
        raise RuntimeError("没有找到唯一的已安装公开版。")
    item = items[0]
    if (item["pluginId"] != KEY or not item["installed"] or not item["enabled"]
            or item["version"] != version or item["marketplaceSource"]["sourceType"] != "local"
            or Path(item["source"]["path"]).resolve() != location):
        raise RuntimeError("插件已禁用或安装来源、版本发生变化，停止更新。")
    cache = HOME / "plugins/cache" / MARKET / PLUGIN / version
    if digest(location) != state["hash"] or digest(cache) != state["hash"]:
        raise RuntimeError("安装内容与记录不符，保留现场，请检查自定义改动。")


def prepare(version, local=False):
    dest = folder(version)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        stage = Path(temp)
        if local:
            if (BASE / ".git").exists() or BASE in ROOT.parents or ROOT in BASE.parents:
                raise ValueError("请从独立解压的官方 ZIP 运行安装。")
            shutil.copytree(BASE, stage, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns("__pycache__"), symlinks=True)
        else:
            preview_release.download(version, stage)
        checksum = digest(stage)
        manifest = read(stage / ".codex-plugin/plugin.json")
        if manifest["name"] != PLUGIN or manifest["version"] != version:
            raise ValueError("插件名或版本不符")
        if dest.exists():
            if digest(dest) != checksum:
                raise ValueError("已有同名目录且内容不同，停止覆盖。")
        else:
            stage.rename(dest)
    return checksum


def recover():
    # Retry only our own interrupted operation, never a different registration.
    pending = read(PENDING)
    state = pending["restore"]
    version = state["active"]
    target = pending["target"]
    number(target)
    if digest(folder(version)) != state["hash"]:
        raise RuntimeError("恢复源已改变，停止操作。")
    if INDEX.exists() and read(INDEX) not in (catalog(version), catalog(target)):
        raise RuntimeError("市场清单已变更，停止恢复。")
    roots = marketplace_roots()
    setup_pending = pending["kind"] == "setup"
    if roots != [ROOT] and not (setup_pending and not roots):
        raise RuntimeError("市场来源不一致，停止恢复。")
    items = cli("list", "--marketplace", MARKET)["installed"]
    for item in items:
        if (len(items) != 1 or not roots or item["pluginId"] != KEY or not item["enabled"]
                or item["version"] not in (version, target)
                or item["marketplaceSource"]["sourceType"] != "local"
                or Path(item["source"]["path"]).resolve() not in (folder(version), folder(target))):
            raise RuntimeError("同名插件已被修改或禁用，停止恢复。")
    idle()
    write(INDEX, catalog(version))
    if not roots:
        cli("marketplace", "add", str(ROOT))
    idle()
    cli("add", KEY)
    verify(state)
    write(STATE, state)
    PENDING.unlink()
    print("已验证", version, state["mode"])


def setup(mode):
    if STATE.exists() or INDEX.exists() or marketplace_roots() or cli("list", "--marketplace", MARKET)["installed"]:
        raise RuntimeError("已存在同名来源或安装记录。请按更新说明检查，未覆盖原安装。")
    version = read(BASE / ".codex-plugin/plugin.json")["version"]
    state = {"active": version, "hash": prepare(version, local=True), "mode": mode, "checked": 0}
    idle()
    write(PENDING, {"kind": "setup", "restore": state, "target": version})
    recover()


def switch(state, version, checksum, rollback=False):
    if digest(folder(version)) != checksum:
        raise ValueError("目标版本内容已改变。")
    verify(state)
    idle()
    updated = dict(state, active=version, hash=checksum,
                   previous=state["active"], previous_hash=state["hash"])
    if rollback:
        updated["mode"] = "locked"
    write(PENDING, {"kind": "switch", "restore": dict(state, mode="locked"), "target": version})
    write(INDEX, catalog(version))
    try:
        idle()
        cli("add", KEY)
        verify(updated)
        write(STATE, updated)
    except Exception:
        recover()
        raise RuntimeError("安装失败，已还原并锁定原版。") from None
    PENDING.unlink()
    print("已切换到", version, updated["mode"])


def run(args):
    idle()
    if args.action == "start" and not args.project.is_dir():
        raise ValueError("找不到项目目录。")
    if PENDING.exists():
        if args.action == "recover" or (args.action == "setup" and read(PENDING)["kind"] == "setup"
                                       and args.mode == read(PENDING)["restore"]["mode"]):
            recover()
            return
        raise RuntimeError("上次安装或切换未完成。请先运行 recover。")
    if args.action == "recover":
        print("没有待恢复的操作。")
        return
    if args.action == "setup":
        setup(args.mode)
        return
    if not STATE.exists():
        raise RuntimeError("尚未配置启动器，请先按说明运行 setup。")
    state = read(STATE)
    if state["mode"] not in MODES:
        raise ValueError("更新模式无效")
    if args.action == "mode":
        state.update(mode=args.mode, checked=0)
        write(STATE, state)
        print("更新模式", args.mode)
        return
    if args.action == "rollback":
        if not state.get("previous"):
            raise RuntimeError("没有可回退的版本。")
        switch(state, state["previous"], state["previous_hash"], rollback=True)
        return
    launch = args.action == "start"
    if state["mode"] == "locked":
        print("版本已锁定", state["active"])
    elif not launch or time.time() - state["checked"] >= 86400:
        verify(state)
        state["checked"] = time.time()
        write(STATE, state)
        try:
            version = preview_release.latest()
            if number(version) > number(state["active"]):
                print("有新版", version)
                if args.action == "update" or (launch and state["mode"] == "auto"):
                    checksum = prepare(version)
                    switch(state, version, checksum)
                else:
                    print("如需安装，请在退出 Codex 后运行 update。")
            else:
                print("当前版本", state["active"])
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as err:
            if not launch or PENDING.exists():
                raise
            print("本次更新未完成。", err)
            verify(state)
    if launch:
        idle()
        subprocess.run([codex(), "app", str(args.project.resolve())], cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for name in ("setup", "mode"):
        commands.add_parser(name).add_argument("mode", choices=MODES)
    for name in ("check", "update", "rollback", "recover"):
        commands.add_parser(name)
    commands.add_parser("start").add_argument("project", type=Path, nargs="?", default=Path.cwd())
    try:
        args = parser.parse_args()
        with exclusive():
            run(args)
        return 0
    except Exception as error:
        print("操作未完成。", error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
