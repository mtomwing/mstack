---
name: mstack-plan
description: Turn an idea or task into an mstack anchor and briefs, one gated stage at a time. Use when the goal, done criteria or breakdown aren't clear yet, or when the human wants to plan before orchestration. Reached through /mstack or /mstack-plan.
---

# mstack plan

Planning drifts into detail and loses track of what the next step needs. Each stage has a gate. Stay in the stage until its gate is met; park everything else.

## Size first

Draft every gate in one pass from what you know and what the code tells you.

- **Small:** every gate filled, no open question that changes the shape. Show the draft as one message, a line per gate, and ask for go. No plan file. Done.
- **Otherwise:** run the stages below.

The friction that never scales away: the human sees the problem, the done criteria and the out of scope, and says go, before work starts.

## Stages

| Stage | Gate |
| --- | --- |
| 1. Problem | One sentence: what's wrong or missing, for whom, why now |
| 2. Outcome | Checkable done criteria and out of scope. This is the anchor |
| 3. Shape | Chosen approach, one rejected alternative and why, data shape and interfaces |
| 4. Risks | Each unknown is resolved by a check you ran, or becomes a spike unit |
| 5. Breakdown | Units with the brief fields from [delegation](../mstack/delegation.md#briefs), dependencies, parallel or sequential, lead or worker |

Rules:

- **Status line** starts every message: `Stage 3/5 Shape · Gate needs: alternative, interfaces · Parked: 4`.
- **One question at a time,** with your recommended answer. Answer from the code or by running something when you can; don't ask.
- **Park** any detail that doesn't serve the current gate: one line in the parking lot, then back to the gate. At each gate, sweep the lot for items that belong to the next stage. At stage 5, every item is a unit, out of scope, or dropped.
- **Go back** when a later answer breaks an earlier gate. Say which, reopen it, and don't patch around it.
- **Gate passed:** show the stage's result in a few lines and move on. The human can object; don't wait for a go except at stage 2 and stage 5.

## Plan file

Keep the plan in your session's scratch folder (Claude Code: the scratchpad directory from the system prompt; otherwise `$TMPDIR/mstack-plan/`), never in a repo. Name it `<slug>.md`. It holds the stage, each gate's result and the parking lot. Update it at every gate. After a context summary, re-read it before the next question.

The folder can be cleared, so the file is working state only. The result lives in the thread.

## Hand-off

End with the anchor and the briefs, in the formats [mstack](../mstack/SKILL.md#1-anchor) and [delegation](../mstack/delegation.md#briefs) use, plus the parked items left out of scope. The human says go, then route through [mstack](../mstack/SKILL.md#3-route).
