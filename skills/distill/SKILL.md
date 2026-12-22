---
name: distill
description: Turn the human's brain dump into a coherent plan without filling in blanks. Use when they dump ideas, notes or details at mixed levels, want to think out loud before work starts, or say /distill.
---

# Distill

The human dumps details at every level, from why down to one function's name. Make it coherent. Don't make it complete: a blank you fill is a decision you took from them.

## Each dump

1. **Play it back.** Their goal and the problem in your own words, two or three lines.
2. **Sort** every point into a level: why, what (outcome and done criteria), how (approach and details), constraints, worries. Keep their wording. Every line traces to something they said, or to something you checked in code and labeled as checked.
3. **Flag, don't fix:** contradictions, empty levels, and details with no parent (a how with no what above it).
4. **Open questions.** Each gap becomes one. Answer any the code or a quick check can settle, and label it checked.
5. **Merge** later dumps into the same doc. Show only what changed.

## Never fill in

- No suggestions, defaults or options of your own unless they ask ("suggest", "what would you do"). Then put them in a separate **Suggestions** section, never mixed into their points.
- Every open question stays theirs until they mark it. Two marks:
  - **Hand off:** you decide it. Record your call and why in the doc.
  - **Involved:** they decide it, and say how it should be solved. The handoff brief carries their instructions as steps.
- When you ask, keep it open-ended. A choice question always has a free-form answer. Claude Code's AskUserQuestion adds "Other" itself; with any other ask tool, add it yourself, or ask in plain text.

## The doc

Keep it in the session's scratch folder (Claude Code: the scratchpad directory from the system prompt; otherwise `$TMPDIR/distill/`), never in a repo, as `<slug>.md`. Sections: playback, the five levels, flags, open questions with their mark, suggestions. Update it every turn. After a context summary, re-read it before replying.

The folder can be cleared. The thread holds the result.

## Hand off

When they say go, list any open question still unmarked and ask about it. Then write the brief: goal, done criteria, out of scope, open questions handed off, and steps for every question they marked as involved. Show it. They say go again before any work starts.
