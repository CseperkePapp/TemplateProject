# Task and Documentation Freshness

**Type:** Canon
**Version:** 1.0.0
**Authority:** canonical
**Verified:** 2026-12-17

---

## Why this exists

A task is written against the project as it looked on one day. The project keeps moving and nothing re-reads the task. By the time someone picks it up, the files it names may have moved, other work may have done it already, or a newer decision may rule out its approach. Tasks have to be reassessed as the project advances, or they drift.

Documentation drifts the same way: a guide, reference or status doc describes the project as it was when it was last checked.

Two habits keep tasks and docs in step. The pickup check stops new drift. The periodic sweep clears drift that has built up.

## The field

Every open task carries one header line:

```markdown
**Checked against:** main@91713d9 (2026-12-17)
```

It names the branch and commit at which someone last confirmed that the task still makes sense. Use your project's integration branch. Set it when the task is created and refresh it after each pickup check and each sweep. Done and cancelled tasks can drop it. A task without the field counts as "unknown": use its `Created` or `Updated` date instead.

## Pickup check (before starting any task)

Do this before writing code or rewording the task. It usually takes a few minutes.

1. **Read what changed since the checkpoint.** `git log --oneline <sha>..origin/<branch> -- <paths the task names>`, or `--since=<date>` without a checkpoint.
2. **Check that the files the task names still exist.** A missing path is the most common sign of drift.
3. **Search newer work for the task ID.** `git log --oneline <sha>..origin/<branch> | grep -w TASK-NNN`, plus a search of your docs and decision log. Other work often absorbs part of a task without updating it.
4. **Check the dependencies.** A dependency that is now done or cancelled may change the scope.
5. **Decide and write the result into the task:**
   - **Still valid:** refresh `Checked against:` and start.
   - **Needs rewording:** update the scope and acceptance criteria first, then refresh the field.
   - **Already done elsewhere** or **contradicts a newer decision:** stop and ask the project owner. Closing a task or changing its priority is the owner's call.

## Documentation

Canon and reference docs already carry a `**Verified:** YYYY-MM-DD` line. Treat it the same way as `Checked against:`; a doc may also record the commit, as in `**Verified:** 2026-12-17 (main@91713d9)`.

- **Before relying on a doc**, look at what changed since it was verified in the areas it describes. If the doc is out of date, fix it or flag it before acting on it.
- **When your work changes what a doc describes**, update the doc in the same change and refresh its `Verified:` line.

## Periodic sweep

Run a sweep after a large merge (a stabilisation pass, an architecture change, a renamed concept), or when the open queue has gone a month without one.

1. List every open task, plus the canon, reference and status docs.
2. Apply the pickup check to each one, read-only.
3. Sort each task or doc into **still valid**, **needs rewording**, **already done by other work**, **contradicts a newer decision** or **duplicate**. Give evidence for every verdict except still valid: a commit, a changed file or the newer record.
4. Save the list as a report (for example `reviews/SWEEP-YYYY-MM-DD.md`) and show it to the owner.
5. Change statuses or wording only after the owner approves. Then stamp every surviving task with the sweep's `Checked against:` commit and refresh `Verified:` on the docs you confirmed.

A sweep classifies and nothing else. It does not reprioritise, merge or rewrite tasks on its own authority.
