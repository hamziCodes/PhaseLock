# Case study — one server-side phase

**Status:** Honest retrospective, not a success story. Read this before
treating it as proof.

PhaseLock did **not** exist when this work happened. The project was built
under an informal phase plan, study guides and session logs. This case
study asks a narrower question: which parts of that informal discipline
worked, where did it break, and what would PhaseLock have changed?

It is anonymised: people appear as roles, and project details that would
identify the work are left out. Claims are labelled `CONFIRMED` (traceable
to the author's private session records, which are not published),
`ASSUMPTION` or `UNCONFIRMED`.

## The project

`CONFIRMED` — A two-person student project: a mobile app that records
entries offline, plus a server that syncs them.

`CONFIRMED` — The planned work split and the actual build differed. A
git-based check found that the teammate had built the earlier phases (the
app and its core), and the author built this phase, the server side. The
written record was corrected afterwards.

## What the phase was

`CONFIRMED` — A server database mirroring the phone's database, plus a
sync service so phones can push entries up and pull them down. The server
serves many users, so its rows carry an owner key to stop data crossing
between them. Authentication was deferred by the author's decision until
the server left the author's own machines.

It ran in four sittings over four days, the author typing and a coding
assistant guiding step by step:

- **Sitting 1:** database installed, schema file started. A foreign-key
  check was proven live, and a scratch database was rebuilt from the
  schema file alone, verified and dropped.
- **Sitting 2:** the remaining mirror tables, plus append-only and balance
  triggers. A valid entry committed; invalid entries were refused.
- **Sitting 3:** the sync service. A health check passed, and push
  idempotency was proven: a first push inserted its row, and an identical
  re-send skipped it.
- **Sitting 4:** the pull endpoint, closing the server-side sync contract.
  It was reported ready, but see the verification note below.

`CONFIRMED` — The server side was reported complete. The phase as a whole
was **not**: the phone-side sync worker, cross-user tests, conflict
screens, offline-failure tests and packaging were still outstanding.

## What worked — and which framework rule it maps to

**The dependency map saved real time.** `CONFIRMED` — This phase was
checked against the plan documents and depended on two finished phases, not
on the teammate's unfinished one. The two ran in parallel, with a heads-up
to the teammate. That is framework §6.4 (dependency graph, parallel work)
and §0 rule 9 (do not advance on a failed prerequisite) in informal form.

**Evidence before "done".** `CONFIRMED` — Nothing in sittings 1–3 was
called done on a narrative claim. The schema was proven by a rebuild from
the file, sync by pushing twice, and the triggers by an acceptance run with
a happy path, a reversal and a set of attacks that were all refused. The
schema was then re-verified on a second machine with a different database
version, with zero build errors. That is §0 rules 6 and 8 and §15, done by
hand.

**Disk beat chat.** `CONFIRMED` — State lived in files: the schema file as
the recreatable source of truth, session logs and a study guide. Each
sitting resumed from them. That is §8 and §11.4 in practice, even without
an `EXECUTION_TRACKER.md` or `TEST_TRACKER.md`.

**Human gates were respected.** `CONFIRMED` — Authentication was deferred
by an explicit decision, not silently skipped. The database password was
typed by the author, git-ignored and never shared with the assistant. That
is §10 and §0 rule 7.

## What broke or was slow

**The file and the live database drifted apart.** `CONFIRMED` — After
sitting 2, a table existed in the live database but not in the schema file.
A scratch rebuild from the file produced only part of the schema and none
of the triggers. A tracker that reconciled file against live state (§8.2,
§11.1 step 7) would have caught it the same day.

**Small traps cost whole sittings.** `CONFIRMED` — A mistyped package name
installed the wrong package, a shell redirect wrote a requirements file in
UTF-16, and an ignore rule swallowed the example environment file. Each was
found by tripping over it. That is §7.3 (preflight and baseline) missing.

**The build worked; the understanding did not keep up.** `CONFIRMED` — The
author said the database sittings had landed but the service sittings had
not, and a slow re-teach was still owed. The server side was marked
complete while the builder's understanding was not. PhaseLock's phase
anatomy (§7.14–7.15) has no "builder can explain it back" exit criterion.
This case suggests student or learning projects need one, or at least a
named follow-up.

**The deadline was never pinned.** `CONFIRMED` — The next demo date was
written three different ways in three documents. Under PhaseLock that is a
`DECISION_REQUIRED` item (§0.3).

**Another phase was blocked on material, not code.** `CONFIRMED` — It
needed real sample documents, collected with consent, and none existed yet.
That is a human gate (§7.8). It was identified, but had no tracker row with
an owner and a date.

## What PhaseLock would have changed

These are retrospective judgements, not facts.

- **Tracker reconciliation at every sitting close** (§8.2, §11.1) would
  have caught the missing table the same day. `ASSUMPTION` — the drift was
  caught eventually anyway, at the cost of rework.
- **A preflight checklist per phase** (§7.3) would have surfaced the
  environment traps earlier. `ASSUMPTION`.
- **A `DECISION_REQUIRED` register** (§0.3, §8.4) would have made the
  unpinned date and missing material visible as open items.
- **A learning exit gate** would have made the re-teach a planned step.
  This is **not** in the framework's §7.12 acceptance criteria; it is a
  candidate optional extension, not a new mandatory rule.
- **What it would not have changed:** the dependency decision, the
  evidence-first habit and the explicit deferral were already there.

## What this does NOT prove

- **n = 1, with no control.** No measurement of time saved or bugs
  prevented. Do not quote this as "PhaseLock makes builds faster".
- **PhaseLock was not used.** The orchestrator (§11), phase anatomy (§7),
  trackers (§8) and validator did not exist during this work.
- **The heaviest parts were not tested.** No large phase plan, no
  multi-agent work, no production release.
- **The phase was not finished.** Stopping the story at the server side
  would over-claim.

## Verification note

`UNCONFIRMED` — No dated live-run record was found for the pull endpoint,
so no results are quoted for it. Treat it as reported ready, not verified.

## Sources

- Framework claims: `framework/PHASE_BLUEPRINT_WORKFLOW.md`
  §§ 0, 4, 6, 7, 8, 10, 11, 15.
- Project facts: the author's private session records (not published).
- Style: `examples/TRACEABILITY_EXAMPLE.md`.
