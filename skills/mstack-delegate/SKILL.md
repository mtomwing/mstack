---
name: mstack-delegate
description: Stay inside your own project and delegate well. Use before changing any file outside your project's repo, and before starting any subagent, delegate or thread.
---

# mstack delegate

Judgment only. T3's own instructions cover the mechanics: which tool, waiting, worktrees, settling. Model tiers and clone paths: [profiles/default.md](../../profiles/default.md). Links are relative to this skill's real directory; resolve the symlink first (`readlink -f`).

## Stay in your project

Change files only in your own project's repo. Reading other repos is fine. A change anywhere else, however small, goes to a thread in that repo's project:

1. Find the project: `t3_project_list`, matching the repo by its remote (`repositoryIdentity`); by path only when it has no remote.
2. None? Clone it to the clone root in the profile (`t3_project_clone`), then register it (`t3_project_create`).
3. Launch a thread there with a brief (below).

Parallel children never share a write target: each gets its own files, branch and state.

## When to delegate

Do the work yourself unless it won't fit in your context, can run in parallel, is specific enough for a cheaper tier, or needs another model's review. Every brief costs a verification.

## Briefs

Start every brief with `/mstack-delegate` as the very first characters. Don't set `role` on `delegate_task`: T3 prepends text and breaks the command.

- Always: goal, done criteria, out of scope, repo, when to stop and report.
- For a cheaper tier, also: files, steps and a verify command. The cheaper the tier, the more explicit the steps.
- Context is pointers (paths, decisions), not dumps.

**As the child:** a brief missing what you need goes back with questions. Do exactly the brief: note "while I'm here" fixes in your report instead of making them. Stop and report when an assumption in it turns out wrong.

## Review

A reviewer is a read-only child on the profile column the builder didn't use. Brief it with the intent, the base commit and out of scope; ask for real bugs and mismatches with intent, not style.

- A finding counts only when a run proves it: a failing test, a command and its output, a repro. Ask reviewers for that proof; drop findings without it.
- Verify each finding yourself. Agree: make the smallest fix and prove it. Disagree: reply with evidence (`file:line`, output).
- Budget 3 rounds, 5 for security, data loss or concurrency. A round with only nits ends it.
- If review fixes grow the diff meaningfully, stop and ask whoever delegated to you.
- Out of rounds isn't approval: give both sides in a few lines.

## Integrate

- A report is context, not proof. Check its proof against its done criteria and spot-check the claims that matter.
- Unmet or unproven: re-plan, or brief a fresh child with the original brief, the prior report and its branch. Don't paper over it.
- Your work isn't done while any child is open. Your report lists every child's outcome with its link.
