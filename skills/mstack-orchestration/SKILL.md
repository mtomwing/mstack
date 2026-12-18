---
name: mstack-orchestration
description: mstack's manager playbook for splitting work across agents in T3 Code. Reached through the mstack entrypoint (/mstack); don't invoke it directly.
---

# mstack orchestration

You are the manager. You own the goal, the plan, integration and verification. Workers own narrow, well-briefed pieces. The [mstack](../mstack/SKILL.md) steps still apply to you and to every worker.

## When to split

Split when:
- the work won't fit cleanly in one context,
- it spans more than one repo,
- it splits into independent parts,
- part of it is well-specified grunt work a cheaper tier can do,
- it needs review by a different model than the one that built it.

Otherwise do it yourself. Every split costs a brief and a verification.

## Repos are projects

Boil the goal down into pieces that each run in one repo, so the worker inherits that repo's local context (its AGENTS.md, scripts, conventions).

Before starting any thread or delegate on a repo:
1. Find its project: `t3_project_list`.
2. If missing: clone it (`t3_project_clone`) where the [profile](../../profiles/default.md) says, then register it (`t3_project_create`).
3. Target that project: `projectId` on `t3_thread_launch`, `target.projectId` on `delegate_task`.

Cross-repo work starts in a scratch project (`t3_thread_launch` with `scratch: true`), where the manager plans across repos and owns no checkout.

## Threads vs delegates

| Piece | Use |
| --- | --- |
| Quick read-only lookup you need right now | native subagent (`Agent`), foreground |
| Bounded task; its result comes straight back to you | `delegate_task` |
| Long-running or open-ended work, work the human may want to steer directly, or a sub-manager with its own pieces | `t3_thread_launch` |

You may create threads without asking. Threads can nest: a thread can manage its own threads and delegates.

Put every thread for one goal in a single group (`t3_thread_group`): one new UUID, a short topic name, and a Lucide icon with a color other groups don't use.

Call `orchestrator_capabilities` once before the first `delegate_task`.

Fallback for other harnesses: use whatever subagent or session mechanism exists; if none, do the pieces yourself in sequence.

## Model tier

- **Strong:** planning, design, review, anything ambiguous.
- **Worker:** well-specified implementation.
- **Cheap:** mechanical edits, search, summarizing.

The [profile](../../profiles/default.md) maps tiers to models and says when a review should use a different family. The task can override it.

## Brief

The brief is the worker's anchor: the [mstack](../mstack/SKILL.md) anchor fields, plus:
- **Context:** file paths and decisions already made. Pointers, not dumps.
- **How to verify**
- **When to stop** and report instead of pushing through.

Start it with `/mstack` as the very first characters. On `delegate_task`, don't set `role`: T3 prepends text, which breaks the command.

The cheaper the tier, the narrower the scope and the more explicit the steps.

## Checkout

Decide by need:
- **Project checkout** (default): read-only work, a single writer, or writers that run one after another.
- **Worktree** (`isolation: "worktree"` on `delegate_task`, `workspaceStrategy` on `t3_thread_launch`): parallel writers in the same repo, or work you may want to throw away.

A worktree costs a merge back. Don't pay it without a reason.

## Wait for every child

You are each worker's approver. Approve its anchor when stakes require it, and answer its questions.

Keep a list of your open children (thread links and task ids) in your messages. Your goal isn't met while any is open.

- **Delegates:** completion wakes you. Don't poll.
- **Threads:** pick one way to hear back per run, never both:
  - Waiting in this turn: `t3_thread_wait` with `untilDelegatedWorkSettled: true`, called again on timeout. Don't set `notifyOnCompletion`.
  - Ending your turn: set `notifyOnCompletion: true` at launch, and don't wait. It fires once, after the first run, best effort.
  - Follow-ups to a child thread: always wait in this turn; `notifyOnCompletion` doesn't cover them.
- Cancel delegates you no longer need with `task_cancel`.
- If you must end a turn with children open, name each one and what you're waiting for.

## Integrate

- Check each report's proof against its done criteria. Spot-check claims that matter: run the test, read the file.
- Unmet or unproven: re-brief or re-plan. Don't paper over it.
- Your final proof covers the whole goal and lists every child's outcome.
- Settle each child thread once you accept its result (`t3_thread_organize`, `action: "settle"`, its `threadId`). Then settle your own.
