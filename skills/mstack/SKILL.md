---
name: mstack
description: Entrypoint for mstack. Invoke at the start of every task, before doing any work. Loads the principles, sets checkpoints, and routes to the right mstack skill.
---

# mstack

Principles: [README.md](../../README.md). Read it once per session.

Every step applies to every task. Scale them, never skip them: a trivial task gets a one-line anchor and a one-line proof. The anchor and proof are always shown, even when the task asks for terse output; that request governs everything else.

## 1. Anchor

Before working, put this in your first message:
- **Goal:** one sentence.
- **Done criteria:** checkable, not vibes.
- **Out of scope:** what you won't touch.

Re-read this at every checkpoint and whenever you're unsure what to do next. If the work no longer fits it, stop and re-plan with me instead of pushing through.

## 2. Checkpoints

Use the stakes level from your instructions or profile. If none is set:
- Non-trivial task: show me the anchor and wait for my go-ahead.
- Irreversible or outward-facing action: always ask first.

## 3. Route

| Situation | Skill |
| --- | --- |
| Small task, fits in one context | none; do it |
| Won't fit one context, spans repos, splits into independent parts, has grunt work for a cheaper model, or needs a different-model review | [orchestration](../orchestration/SKILL.md) |

## 4. Prove done

End your final message with the proof. Map each done criterion to evidence: a command and its output, a test, a screenshot. Report unmet criteria plainly. No claim without evidence.
