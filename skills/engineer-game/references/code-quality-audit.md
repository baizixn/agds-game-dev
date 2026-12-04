# Existing code quality audit

Use this workflow to assess existing code against the user's decision and project stage. Treat the audit as read-only by default. Confirm the repository, project stage, scope and reviewed revision. If the scope includes uncommitted work, state how the reviewed subset was identified and what cannot be reproduced from the revision alone. Use the current project rules and approved facts. Keep any unknown stage or release condition explicit.

## Define coverage before scanning

For a repository-wide audit, choose a primary flow and sample the relevant boundaries: lifecycle and shared state, build and runtime configuration, and regression entry points. Add resource, data, network or other paths when relevant to the requested decision. For a focused audit, follow the affected flow and its actual callers. Record what was inspected, sampled or skipped. Counts and searches can guide sampling. Support a material finding with a traced path and its selection conditions.

## Trace to the deciding behavior

- Follow the normal entry through the effective configuration, lifecycle and failure branches to the effect on a player, editor, caller or build. Explain when the path is reachable. Keep a plausible cause separate from a reproduced symptom and a confirmed cause. Use a current, authoritative clarification when it supersedes an earlier hypothesis.
- At a development-to-release boundary, trace the target build entry, profile or generated override, selected settings and final consumer. Check diagnostics, test hooks or defaults when they can affect that build. A development default may serve a valid debugging purpose. If release inputs or the packaged result are unavailable, identify the specific inspection or artifact needed to confirm effective behavior.
- When assessing regression reliability, trace a representative check from invocation through failure detection to the signal the invoking automation actually consumes. This could be a process exit, structured report or another documented result. Distinguish a missing or stale entry, a failure that gets lost, and an intentional manual probe. Absence of a particular framework establishes only that framework's absence.

## Report for the decision

Prioritize each finding by observed impact, reachability, evidence strength, and the stage at which it matters. Separate current blockers, future transition or release conditions, and maintainability debt using the project's vocabulary. Give the relevant location, causal path, affected outcome, and smallest decisive next check. Label static findings, historical runs and newly observed behavior accurately. A build, runtime, device or performance claim needs evidence at that level. Continue the authorized static assessment when those checks are unavailable. Give a focused list and coverage limits. Reserve acceptance verdicts for a separate Candidate review and avoid aggregate quality scores without an agreed rubric.

