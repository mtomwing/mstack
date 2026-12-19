---
name: mstack-improve
description: Mine agent transcripts for mstack's measures and propose changes to mstack for the human's review. Use when asked to improve mstack, review how it's doing, or on its schedule. Reached through /mstack or /mstack-improve.
---

# mstack improve

Every human intervention is a bug report against mstack. Find them in transcripts, trace each to a cause, and propose the change that removes it. The human decides; you never change mstack in this skill.

## 1. Measure

Run [measure.py](measure.py) for the window (default: last 7 days), then again for the window before it:

```
python3 measure.py --since 2026-12-01 > <scratch>/now.json
```

It reads Claude Code transcripts (`~/.claude/projects`) and keeps sessions that used mstack. Its output holds private text: keep it in your scratch folder. Sessions on other providers: read them with `t3_thread_search` and `t3_thread_read`, and count them by hand.

Mechanical, from the script: human messages per root session, compactions per session, strong-tier token share, manual skill invocations besides `/mstack`, longest unattended run, report words, entrypoint lines. Its human/agent/system split is heuristic: correct it while you read.

## 2. Read

For each root session, read every human message after the first in context. Label it once:

| Label | Means | Feeds |
| --- | --- | --- |
| Checkpoint | A reply where mstack planned a stop | Checkpoint yield: share that changed something, not a plain "go" |
| Grant | Widened autonomy ("you may merge") | Grants promoted: the same grant in 3+ sessions |
| Drift | Pulled the agent back to the goal | Drift corrections |
| False done | Found that a claimed "done" wasn't | False-done rate, per proof given |
| Other | Any other unplanned correction or question | Unplanned interventions |

Then read each final proof: count claims with no evidence and no "inferred" label (unproven claims). In delegated sessions, the approver's replies count the same way.

## 3. Propose

Group labelled messages by cause, not symptom. Per cause, one proposal:

- **Change:** the smallest edit that removes the cause. Prefer, in order: a script or check, a structural step (table row, gate, field), then prose. Prose only when no structure fits, and say why.
- **Theme:** which of the four it serves. None: drop it.
- **Evidence:** counts and session ids. No quotes.
- **Moves:** which measure should change, and which way.

At most five proposals, strongest evidence first. A principle change in README is a proposal like any other; mark it, it needs explicit approval. A low-yield checkpoint is a candidate to move to an agent or drop. A promoted grant becomes a profile default.

## 4. Report

Scrub first: proposals land in a public repo. No paths, project or host names, employers, or transcript text. Paraphrase into a generic case.

Then report: a table of every measure for this window and the one before, then the proposals. Approved proposals become ordinary mstack work, one commit each. The rest are dropped, not kept.
