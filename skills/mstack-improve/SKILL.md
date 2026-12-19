---
name: mstack-improve
description: Mine T3 Code threads for mstack's measures and propose changes to mstack for the human's review. Use when asked to improve mstack, review how it's doing, or on its schedule. Reached through /mstack or /mstack-improve.
---

# mstack improve

Every human intervention is a bug report against mstack. Find them in threads, trace each to a cause, and propose the change that removes it. The human decides; you never change mstack in this skill.

The source is T3 Code threads, whatever harness or model ran them. Without T3, read the harness's own session logs into the same rows.

## 1. Collect

Collecting is mechanical and costs context: give it to a cheap-tier worker ([delegation](../mstack/delegation.md)) with this section as the brief, plus the window (default: the last 14 days) and an absolute output path in your scratch folder.

1. `t3_thread_list` with `allProjects` and `includeSubagents`. It's ordered by `updatedAt`: page with `cursor` until a whole page was updated before the window. Keep threads created in the window. Skip running threads; yours is one.
2. For each: `t3_thread_read` with `afterPosition: -1`, `maxCharsPerItem: 400`, paging with `nextPosition` until `hasMore` is false.
3. Read the last assistant message whole: `t3_thread_read` with its `itemId` and `maxCharsPerItem: 20000`.
4. Write one JSON line per thread:

```
{"thread": threadId, "link": link, "group": group.name or null, "created_by": thread createdBy,
 "model": model, "created": createdAt,
 "messages": [{"by": "user" | "agent" | "assistant", "at": updatedAt, "text": first 400 chars, "words": full word count}]}
```

`by` is the item's `createdBy` for a `user_message` (the human, or an agent sending to this thread), `assistant` for an `assistant_message`. Skip every other item type. `words` comes from step 3 for the last assistant message; elsewhere count the 400 chars.

Rows hold private text: never write them inside a repo.

## 2. Measure

```
python3 summarize.py <rows> --strong <strong-tier models from the profile>
```

Run it on this window and the one before. It keeps threads that used mstack and gives: human messages per root thread, manual skill invocations besides `/mstack`, strong-tier share of threads, longest unattended run, report words, entrypoint lines. T3 has no token counts or compaction events: report those two README measures as not measured.

## 3. Label

For each message in `to_label` (the human's messages after the first), read it in its thread and label it once:

| Label | Means | Feeds |
| --- | --- | --- |
| Checkpoint | A reply where mstack planned a stop | Checkpoint yield: share that changed something, not a plain "go" |
| Grant | Widened autonomy ("you may merge") | Grants promoted: the same grant in 3+ threads |
| Drift | Pulled the agent back to the goal | Drift corrections |
| False done | Found that a claimed "done" wasn't | False-done rate, per proof given |
| Other | Any other unplanned correction or question | Unplanned interventions |

Then read each thread's final proof: count claims with no evidence and no "inferred" label (unproven claims). In delegated threads, label the approver's replies the same way.

## 4. Propose

Group labelled messages by cause, not symptom. Per cause, one proposal:

- **Change:** the smallest edit that removes the cause. Prefer, in order: a script or check, a structural step (table row, gate, field), then prose. Prose only when no structure fits, and say why.
- **Theme:** which of the four it serves. None: drop it.
- **Evidence:** counts and thread links. No quotes.
- **Moves:** which measure should change, and which way.

At most five proposals, strongest evidence first. A principle change in README is a proposal like any other; mark it, it needs explicit approval. A low-yield checkpoint is a candidate to move to an agent or drop. A promoted grant becomes a profile default.

## 5. Report

Scrub first: approved proposals land in a public repo. No paths, project or host names, employers, or thread text. Paraphrase into a generic case.

Then report: a table of every measure for this window and the one before, then the proposals. Approved proposals become ordinary mstack work, one commit each. The rest are dropped, not kept.
