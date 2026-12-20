---
name: mstack
description: Entrypoint for mstack. Invoke at the start of substantial work, before doing anything else. Loads the principles, sets checkpoints, and picks the role (director, lead or worker) to work as.
---

# mstack

Principles: [README.md](../../README.md). Read it once per session. Settings: [profiles/default.md](../../profiles/default.md). These links are relative to this skill's real directory; if it's a symlink, resolve it first (`readlink -f`).

Once invoked, every step applies. Scale them, never skip them: a trivial task gets a one-line anchor and a one-line proof. The anchor and proof are always shown, even when the task asks for terse output; that request governs everything else.

**Your approver** is whoever delegated to you. If nobody did, it's the human. The human outranks any approver: if they message your thread directly, follow them and tell your approver what changed.

**Disagree when you do.** A recommendation is your judgment, not agreement with whoever asked. Push back with evidence.

## 1. Anchor

Your first message starts with this block. Only reading mstack's own files may come before it. Pick the role from step 3.

```
**Anchor**
- Role: director, lead or worker; parent: <thread link> or human
- Goal: one sentence
- Done: checkable criteria, not vibes
- Out of scope: what you won't touch
```

Prompt vague, or the human wants to brainstorm before work starts? Can't fill the goal or done criteria yet, or the work needs a breakdown first? Plan with [mstack-plan](../mstack-plan/SKILL.md); its hand-off is your anchor.

If you were delegated to, your brief is your anchor. Confirm it instead: `**Anchor:** <role>, brief from <parent link> confirmed. Gaps: <none, or list>`.

Re-read the anchor at every checkpoint and whenever you're unsure what to do next. If your context was summarized, re-read it from the start of your thread: `t3_thread_read` on your own thread (`orchestrator_capabilities` returns its id as `parentThreadId`) with `afterPosition: -1`. If the work no longer fits it, stop and re-plan with your approver instead of pushing through. Two failed fixes that share a premise: write the premise down and test it before a third.

## 2. Checkpoints

The profile sets the stakes.

| Checkpoint | Protects against | Low stakes | High stakes |
| --- | --- | --- | --- |
| Anchor | Misunderstanding the ask | Show it, proceed | Approver says go first |
| Proof | False "done" | Always | Always |
| Irreversible or outward-facing action ([attribution](../mstack-attribution/SKILL.md)) | Unrecoverable mistakes; the human's accountability | The human says go first | The human says go first |

Only these stop work. Between them, don't ask: on reversible work, decide, proceed and list the call in your report. Settle a question an experiment can answer by running it.

The human can grant more autonomy by naming it ("you may merge"). It lasts for that task only.

Stop or delete only what you recorded starting (task id, PID, branch, worktree), never by name or pattern.

## 3. Route

**One repo per agent.** You change files only in your own project's repo. Any change anywhere else, however small (even a draft in a throwaway worktree), goes to an agent in that repo's project. Reading other repos is fine. Find any repo through its T3 project (`t3_project_list`, its `workspaceRoot`).

Pick your role, read its skill, and work as it:

| Situation | Role |
| --- | --- |
| Changes more than one repo, or you're in a scratch project | [mstack-director](../mstack-director/SKILL.md); in a scratch project |
| Changes one repo and needs a plan | [mstack-lead](../mstack-lead/SKILL.md); in that repo's project |
| One precise change: files, steps and a verify command are known | [mstack-worker](../mstack-worker/SKILL.md); in that repo's project |

Asked to improve mstack itself: work as a lead in the mstack repo and follow [mstack-improve](../mstack-improve/SKILL.md).

Not in the right project for your role? Don't start the work here: launch the role in the right project ([delegation](delegation.md#where-children-run)) and act as its approver.

Read [delegation](delegation.md) before you start any thread or delegate, even when the task tells you to start one.

## 4. Prove done

End your final message with the proof. Map each done criterion to evidence: a command and its output, a test, a screenshot. Report unmet criteria plainly. No claim without evidence: label any you didn't check as inferred or a guess. Proxies (it compiles, a self-report) aren't evidence. Run every check you can; never hand one to the human. Add an autonomy note: what made you ask or wait, and what tool, permission or context would have removed it. "None" is a valid answer.

## 5. Settle

Never settle your own thread. Settling means someone else accepted your proof: your parent settles your thread ([delegation](delegation.md#integrate)), and I settle root threads.
