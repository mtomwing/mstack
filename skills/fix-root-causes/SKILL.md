---
name: fix-root-causes
description: Use when debugging, or when a check fails and you're about to add a guard, retry or workaround. Trace the symptom to the first place the system went wrong and fix it there.
---

# Fix root causes

Fix the fault, not the place where it surfaced. The root cause is the first place the system did something it should not do, or failed to handle a state it should handle.

- Reproduce first. Ask "why" until the answer is a wrong decision in the code. When stuck, instrument and read the actual state.
- Ask whether the state that triggered the symptom is legitimate. If it is, handle it where the code broke. If it should never exist, a check there hides the bug: find what produced it. Guards, retries, swallowed errors, clamped values and discarded state are the usual ways to hide a bug.
- Two fixes that share a premise failed? Write the premise down and test it before a third.
- Fix the pattern, not the instance. Find every place with the same fault.
- If the deciding fact took a deep dig, propose the cheap, always-on signal that would have shown it at first look.

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT License.
