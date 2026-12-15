# Assisted Preview feedback

The member speaks naturally; the Agent prepares the record. Use an Issue for a problem or suggestion. Use a PR only when there is an actual authorized change to review. The member need not know either term.

## Prepare from the conversation

1. Respect the user's choice. An offer alone creates no draft. Skip, project-only or silence means no public follow-up on this item. Honor “不再提示” for the rest of this conversation unless reversed. Never change settings or promise cross-session persistence. A later direct request still works.
2. Before writing anything, reduce the observation to a short title, observable effect and intended result. Use only verified, shareable details. Check every field, including the title. Omit identifiers, personal paths, project names, design, code, assets, credentials, raw logs and conversation excerpts. Leave uncertain details out. Ask only if the meaning or destination is unclear. Never pass raw material to the helper.
3. Use [AGDS Issues](https://github.com/baizixn/agds-game-dev/issues) for AGDS feedback. Keep game fixes in their own repository. Check current task records for a matching draft or confirmed Issue. Reuse them. Extra comments require their own authorization. Do not send draft text to remote search while preparing it.
4. “帮我反馈” or accepting an offer permits local preparation. Show the exact destination, title and complete body. Explain that the public Issue will display the submitting GitHub account. Keep that notice outside the Issue text. Send only when explicit authorization covers the displayed destination and content. Reuse an existing approval within scope. If a change falls outside it, show the revised preview and obtain permission first.

## Optional local helper

When Python 3.11+ is available, the Agent may write curated UTF-8 JSON and run the bundled helper. The member does not run commands or configure tokens. With no Python, produce the same Markdown draft directly.

```json
{
  "observed": "交付后没有说明怎样打开成果。",
  "expected": "提供打开入口，以及实际验证过什么。",
  "context": "使用 AGDS 完成一个小任务。",
  "version": "未确认",
  "reproduction": "目前只有一次观察，尚未独立复现。"
}
```

`observed` is required; `title`, `context`, `expected`, `version`, and `reproduction` are optional strings. The Agent authors the JSON from already shareable material. Use a new output directory under the current task's allowed local records, outside the shared plugin source. Do not put game feedback in the AGDS repository.

```text
python -X utf8 <this-skill>/scripts/prepare_feedback.py --input <curated.json> --output-dir <new-feedback-directory>
```

By default the helper writes only `feedback.md` and `packet.json`. It runs offline and reports `prepared`. Its digest identifies the draft only. It rejects some obvious credentials, email addresses and personal paths before creating output. It cannot identify every sensitive detail. On rejection, remove private material and review again. Rephrase harmless field-like examples such as “凭据：未配置” as “没有配置凭据”. Apply the same review to manual drafts. Repeating an identical request preserves the files. Use a fresh directory for any change.

Only after sending is authorized, the optional `--repo-url https://github.com/baizixn/agds-game-dev` in a fresh directory can generate `issue-url.txt`. Opening a prefilled link transmits the title and body. For URLs over 1,800 characters, use the plain form link and copy the full approved text from the packet.

## Submit with existing tools

- After authorization, use an available GitHub connector or the browser's authenticated GitHub Issue form. Respect the user's selected browser. Do not request a password or token in chat.
- If a send was attempted and its outcome is unclear, record “提交结果待确认” with the destination and draft reference in the current task. On return, reconcile that attempt before considering another send. While unresolved, retain the draft and stop, even offline.
- If login is needed, let the member sign in through the normal browser. If access, browser control or network is unavailable before sending, hand over `feedback.md` with “尚未提交；将此文件转交维护者即可”. Do not claim an automatic background retry or upload.
- Fill the reviewed content and submit within the authorized scope. Verify the created Issue's canonical URL, title/body and repository before reporting success. Record that confirmed URL and status in the current task's local records. If the click/API response is uncertain, inspect the resulting page or search for that exact report first. Never retry automatically.
- Do not treat opening a form, a generated link, a screenshot of a draft, or a helper exit code as submission evidence. If the user chooses to submit manually, report a prepared draft until the resulting Issue is independently observed or supplied, with the evidence source stated.

## Assist an actual contribution

When a member asks “把这次修复提交到线上” after solving and testing a problem, treat this as authorization to submit the identified fix to the established review destination, including its required branch, commit, push and PR steps. Do not make the member restate known details or reconfirm these steps. If the destination or file scope is materially ambiguous, prepare everything else and ask only about that ambiguity. A request to prepare a draft alone does not authorize sending it.

Recover these from the conversation and actual files, rather than asking the member to fill a form:

- Original symptom, expected behavior, and a minimal shareable reproduction.
- What changed and why, with the actual selected files/diff; distinguish implemented changes from suggestions.
- Which checks actually ran, their results and relevant raw evidence; list failures, skipped and Not Run checks honestly. Contributor self-tests are not independent review.
- Starting version, current limitations/regression risk, and how the change could be reverted.
- What the maintainer needs to review or verify, linked to the resulting commit and PR.

Before Git changes, confirm the authoritative working copy, HEAD, dirty paths and allowed files. Determine whether the fix belongs to the game project or shared AGDS; do not upload game code/evidence to AGDS. Keep the underlying capability evolution's qualification, single owner, validation and review rules. A pending review need not prevent submitting a clearly marked Candidate PR; required review still gates adoption. If no implementation exists, prepare an Issue instead of manufacturing an empty PR.

Use a separate `codex/` branch. Inspect the selected diff and any proposed attachments; stage only the authorized files, including needed source/test files but excluding unrelated changes and credentials. Preserve existing staged work; when it is mixed, use an isolated worktree after the standard root/HEAD preflight, and copy only the authorized changes. Never use blanket staging to collect unknown project files. Match collected artifacts to the checks that produced them; rerun only checks invalidated by later changes or still required by the task. Prepare the PR body with the facts above.

Show a short submission summary (repository/base branch, selected files, checks and limitations), then proceed within the existing authorization. Use Git to commit/push and an available tool for the hosting service or authenticated browser to create the PR. Verify the remote branch/commit and resulting PR's repository, base/head and diff before returning its URL. Pushing a branch is not proof that a PR exists: if PR creation is unavailable, report the pushed branch/commit and “PR 尚未创建”. If a response is ambiguous, reconcile remote state before retrying. Without write access, hand the description and an inspected patch/artifact bundle containing the selected actual files to the maintainer, clearly marked not uploaded. Do not collect an entire project by default.

The AGDS Owner reviews and validates incoming Candidates, chooses which to adopt, then authorizes a combined release. PR creation is not merging, adoption or release; no default push to main, version change, or installation follows from submission.
