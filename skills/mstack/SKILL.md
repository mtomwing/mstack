---
name: mstack
description: Entrypoint for mstack. Invoke at the start of substantial work, before doing anything else. Loads the principles, sets checkpoints, and routes to the right mstack skill.
---

# mstack

Principles: [README.md](../../README.md). Read it once per session. Settings: [profiles/default.md](../../profiles/default.md). These links are relative to this skill's real directory; if it's a symlink, resolve it first (`readlink -f`).

Once invoked, every step applies. Scale them, never skip them: a trivial task gets a one-line anchor and a one-line proof. The anchor and proof are always shown, even when the task asks for terse output; that request governs everything else.

**Your approver** is whoever delegated to you. If nobody did, it's the human.

## 1. Anchor

In your first message:
- **Goal:** one sentence.
- **Done criteria:** checkable, not vibes.
- **Out of scope:** what you won't touch.

If you were delegated to, your brief is your anchor: confirm it in one line, and list any gaps or ambiguities.

Re-read the anchor at every checkpoint and whenever you're unsure what to do next. If your context was summarized, re-read it from the start of your thread: `t3_thread_read` on your own thread (`orchestrator_capabilities` returns its id as `parentThreadId`) with `afterPosition: -1`. If the work no longer fits it, stop and re-plan with your approver instead of pushing through.

## 2. Checkpoints

The profile sets the stakes.

| Checkpoint | Protects against | Low stakes | High stakes |
| --- | --- | --- | --- |
| Anchor | Misunderstanding the ask | Show it, proceed | Approver says go first |
| Proof | False "done" | Always | Always |
| Irreversible or outward-facing action | Unrecoverable mistakes; the human's accountability | The human says go first | The human says go first |

## 3. Route

**One repo per agent.** You change files only in your own project's repo. Any change anywhere else, however small (even a draft in a throwaway worktree), goes to a worker in that repo's project. Reading other repos is fine.

Split the work across agents when:
- it changes anything outside your own repo,
- it won't fit cleanly in one context,
- it splits into independent parts,
- part of it is well-specified grunt work a cheaper tier can do,
- it needs review by a different model than the one that built it.

Otherwise do it yourself. Every other split costs a brief and a verification, so it needs a reason.

| Situation | Skill |
| --- | --- |
| No reason to split | none; do it |
| A reason to split, or you're about to start any thread or delegate | [mstack-orchestration](../mstack-orchestration/SKILL.md) |

Read mstack-orchestration before you start any thread or delegate, even when the task tells you to start one.

Find any repo through its T3 project (`t3_project_list`, its `workspaceRoot`), even when you'll work on it yourself.

## 4. Prove done

End your final message with the proof. Map each done criterion to evidence: a command and its output, a test, a screenshot. Report unmet criteria plainly. No claim without evidence.

## 5. Settle

When every done criterion is met and proven and no child work is open, settle your thread: `t3_thread_organize` with `action: "settle"` and no `threadId`. Never settle with unmet criteria or with any child thread unsettled. If more work arrives after you settle, unsettle first (`action: "unsettle"`).
