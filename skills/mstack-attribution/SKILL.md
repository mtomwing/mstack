---
name: mstack-attribution
description: Mark agent-written text that leaves the session. Use before a commit, a PR, or any comment, review, issue or message posted on the user's behalf.
---

# Attribution

Readers of outward-facing text should know an agent wrote it, and which one. The human is responsible for agent output, so it goes out on their behalf. The profile's Attribution section ([profiles/default.md](../../profiles/default.md)) overrides any rule here.

## Who

Name every model that wrote part of the work, plus the harness. Use the human-readable name the harness reports; never guess or substitute one. If no model is reported, name the harness alone. For delegated work, take each child's model from the target you launched it with.

## Where

| Surface | Form |
| --- | --- |
| Commit | The trailer the harness supplies |
| PR description | Last line: `Created with <models> in <harness>.` |
| PR, issue or review comment | Top: `> [!NOTE]` / `> 🤖 **<model> on behalf of <user>**`, reply below |
| Chat message | First line: `🤖 <model> on behalf of <user>` |
| Text the human asked to post verbatim | None |

One attribution per item. No footers, signatures or second notes.

## Before posting

- Posting is outward-facing: the human says go first ([checkpoints](../mstack/SKILL.md#2-checkpoints)).
- Check the whole text, quotes and attachments for secrets and private details.
- After posting, confirm a URL came back.
