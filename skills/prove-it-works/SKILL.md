---
name: prove-it-works
description: Use after finishing a task and before saying it's done, fixed or working. Verify against the real artifact, not a proxy, self-report or "it compiles".
---

# Prove it works

Check the real thing directly: run the feature, read the actual value, inspect the diff. Proxies (file mtimes, self-reports, cached output, "it compiles", a child's report) don't count. When a check fails, suspect how you checked before the system.

- Map each done criterion to its evidence: a command and its output, a test, a screenshot. Report unmet criteria plainly.
- Label any claim you didn't check as inferred or a guess.
- Run every check you can. Never hand one to the human.
- Script the check when you can: a rerunnable script beats a one-time look. Commit it only when the trail must be auditable later.

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT License.
