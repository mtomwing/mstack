---
name: mstack-engineering
description: My engineering principles. Use before designing, writing, changing, refactoring or testing code, and when reviewing a diff.
---

# mstack engineering

Apply the principles whose "when" matches the work. Each one is a default, not a ritual: keep boring code when the shape is clear, local and unlikely to grow.

## Shape

**1. Domain model first.** Get the types and data shape right before writing logic; the logic should follow from them. *When:* before writing logic, or when a feature grows another if/else branch or a second flag that must stay in sync with the first.
Encode the domain in a structure (state machine, typed model, registry, discriminated union) instead of conditionals spread across files. Distrust an abstraction that adds indirection without removing branches or invalid states.

**2. Deep modules, lean interfaces.** Hide a lot of work behind a small, simple interface. *When:* adding a function, class, module or API.
Collapse layers that only forward: wrappers with one caller, adapters with no second implementation, pass-through methods.

**3. Parse, don't validate.** Untrusted input becomes a trusted type at the edge, so its complexity stays on the outskirts and never reaches the core. *When:* handling CLI args, config, environment, files, network or API responses.
Parse it where it enters into a type that can't hold a bad value. Inside, trust that type: no re-checks, no redundant nil checks.

**4. Stateless core, state at the edges.** Prefer stateless code, and isolate where state leaks into the system ("functional core, imperative shell"). *When:* adding state, caching, I/O, or anything mutable.
Keep domain logic in pure functions that take values and return values. Reads, writes, clocks and caches live in a thin shell that calls them. Shrink state scope: returns over mutations, locals over fields, fields over globals. Derive instead of syncing.

## Process

**5. Get feedback sooner.** The best feedback is the one that arrives earliest; order work so each step ends in a check you can run now. *When:* planning a change, or doing more than one step before checking anything.
Work in small units that each end in a check, and don't move on until it passes. Pick the fastest check that's real: a test over a deploy, a script over a manual look.

**6. Code explains itself.** Names, types and structure carry the meaning, not comments or separate docs. *When:* naming, structuring, or about to write a comment.
A comment is for a reason the code can't show: a constraint, a workaround, a link. No comments that restate the code, and no docs that drift from it. A reader should answer "where does X come from?" and "what can change X?" in 30 seconds.

**7. Test behavior, not implementation.** A test should break when the behavior breaks, and only then. *When:* writing, changing or keeping a test.
Assert what callers can observe: return values, errors, state they read back, effects on outside systems. Keep a test that fails when the behavior breaks and passes when only the internals change. Derive the expected value from the requirement, not from the code under test.

**8. Prefer idempotent operations.** Running it again, even after a crash, ends in the same state as running it once. *When:* writing anything that changes state: deploys, migrations, scripts, jobs, setup steps.
Read the current state, compare it to the goal, apply only the difference. Anything a run leaves behind (lock, temp file, half-written record) must be recognizable as stale. Write to a temp path and rename into place.

**9. Redesign for a new requirement; don't bolt it on.** Build what you would have built if the requirement had been there from the start. *When:* a new requirement changes an assumption the design was built on.
Carry it through every reference: types, docs, examples. Deliver it in steps.

**10. Remove before you add.** Make the smallest change that solves the problem, and cut dead weight first. *When:* sizing any change.
Cut dead code and redundant checks first, then build on the simpler base. Design for observed use, not speculative cases. Leave the code a little simpler than you found it.

## Longevity

**11. Plan for v2 of every external contract.** Anything outside parties write or read (file formats, config, APIs, messages, stored data) will change; design for that from v1. *When:* defining a format, schema, API or config that outlives one release.
Put a version in it. Read tolerantly: take what you need, ignore unknown fields ("tolerant reader"). Keep each version's parsing at the edge (3) and convert to one internal model, so old versions don't reach the core. This isn't speculative features, only room to change.

**12. Design for how it ages.** Decide how the system behaves after months of running, not just on day one. *When:* adding storage, logs, caches, queues, files, or anything that accumulates.
Every store that grows has a bound or a cleanup: retention, pruning, compaction, archiving. Ask what the DB, disk and logs look like in a year, and what cruft builds up. Make degradation visible and graceful: a size or age you can check, a failure that says what to clean.

**13. Grow the architecture only as needed.** Start with the simplest form that works, structured so it can grow without a rewrite ("ports and adapters"). *When:* choosing how something is delivered: script, CLI, desktop app, service, API.
A script is fine until it isn't. Keep domain objects and utilities in a core that doesn't know how it's delivered, so script → desktop app → API + web app only adds adapters around the same core.
