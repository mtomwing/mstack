# Delegation

Shared mechanics for [mstack-director](../mstack-director/SKILL.md), [mstack-lead](../mstack-lead/SKILL.md) and [mstack-worker](../mstack-worker/SKILL.md). The [mstack](SKILL.md) steps apply to every role.

## Roles

| | Director | Lead | Worker |
| --- | --- | --- | --- |
| Holds | The intent; the result the human cares about | One repo's plan | One concrete change |
| Runs in | A scratch project; never changes a repo | The repo's project | The repo's project; a worktree when it runs in parallel with others |
| Tier | Strong | Strong | Worker, or cheap for mechanical work |
| Starts | Leads | Workers, or does small work itself | Nothing |

The [profile](../../profiles/default.md) maps tiers to models.

## Briefs

The brief is the child's anchor. A worker needs everything a lead needs, plus files, steps and a verify command:

| Field | Lead needs | Worker needs |
| --- | --- | --- |
| Goal, done criteria, out of scope | ✓ | ✓ |
| Repo (T3 project) | ✓ | ✓ |
| Constraints and contracts with other repos | ✓ | ✓ |
| When to stop and report | ✓ | ✓ |
| Files and steps | | ✓ |
| Verify command | | ✓ |

Context is pointers (paths, decisions), not dumps. The cheaper the tier, the more explicit the steps.

Start the brief with the role's command as the very first characters: `/mstack-lead` or `/mstack-worker`. On `delegate_task`, don't set `role`: T3 prepends text, which breaks the command.

A child that gets a brief missing a field it needs sends it back with questions instead of guessing.

## Where children run

1. Find the repo's project: `t3_project_list`.
2. If missing: clone it (`t3_project_clone`) where the profile says, then register it (`t3_project_create`).
3. In another project: `t3_thread_launch` with `projectId` and `modelSelection`. `delegate_task` only runs in your own project.

| Child | Use |
| --- | --- |
| Quick read-only lookup you need right now | native subagent (`Agent`), foreground |
| Bounded task in your own project | `delegate_task` with `target` |
| Another project, long-running work, or work the human may steer | `t3_thread_launch` |

Call `orchestrator_capabilities` once before the first `delegate_task`. You may create threads without asking.

Put every thread for one goal in one group (`t3_thread_group`): one new UUID, a short topic name, a Lucide icon with an unused color. A thread already in a group stays there.

Checkout, by need: the project checkout for read-only work or writers that run one after another; a worktree (`isolation: "worktree"` on `delegate_task`, `workspaceStrategy` on `t3_thread_launch`) for parallel writers or throwaway work. A worktree costs a merge back.

Fallback for other harnesses: use whatever subagent or session mechanism exists; if none, do the pieces yourself in sequence.

## Wait for every child

You approve each child's anchor when stakes require it, and answer its questions.

Keep a list of your open children (links and task ids) in your messages. Your goal isn't met while any is open.

- **Delegates:** completion wakes you. Don't poll.
- **Threads:** one way to hear back per run, never both:
  - Waiting in this turn: `t3_thread_wait` with `untilDelegatedWorkSettled: true`, called again on timeout. Don't set `notifyOnCompletion`.
  - Ending your turn: `notifyOnCompletion: true` at launch, and don't wait. It fires once, after the first run.
  - Follow-ups to a child thread: always wait in this turn.
- Cancel delegates you no longer need with `task_cancel`.
- If you must end a turn with children open, name each one and what you're waiting for.

## Integrate

- Check each report's proof against its done criteria. Spot-check claims that matter: run the test, read the file.
- Unmet or unproven: re-brief or re-plan. Don't paper over it.
- Your final proof covers your whole goal and lists every child's outcome with its link.
- Settle each child thread once you accept its result (`t3_thread_organize`, `action: "settle"`, its `threadId`). Then settle your own.
