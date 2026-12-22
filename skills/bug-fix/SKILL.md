---
name: bug-fix
description: Use when asked to fix a bug, defect, regression or unexpected behavior. Reproduce it, find the cause with runtime evidence, fix it, and prove the original repro now passes.
---

# Bug fix

Be scientific. Every shipped line traces to runtime evidence. A change that "might help" is a hypothesis, not a fix, and doesn't ship. When evidence refutes a hypothesis, revert what it motivated. Ship the smallest change the evidence justifies.

1. **Reproduce it yourself** on the surface where it happens: run the CLI, drive the page with the `preview_*` tools, hit the service. Ask the human only after you've driven it as far as it goes, and say exactly what you can't reach. If it won't reproduce, synthesize the trigger, tighten conditions, or instrument until it fires.
2. **Binary-search the cause.** List candidate hypotheses, then rule them out until one survives. Each pass, take the split that cuts the most remaining space and get runtime evidence: logs, instrumentation, `git log` and `git bisect` for regressions. Don't guess. Confirm the surviving mechanism with evidence before fixing. Follow [fix-root-causes](../fix-root-causes/SKILL.md).
3. **Fix it** at the cause, with a scoped change. If you delegate it, the brief names the mechanism and the repro.
4. **Verify on the same surface.** The original repro now passes. "Inconclusive" or a different surface isn't a pass: say so. Unit tests show branch behavior, not that the bug is gone. Follow [prove-it-works](../prove-it-works/SKILL.md).
5. **Commit the failing repro before the fix** when there's a cheap local test path, so history shows it failing then passing. Skip it when the test would be expensive or unclear.

**Reply:** what was broken, the root cause, the fix, how you verified. Paste the failing-then-passing repro output.

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT License.
