# Epics

An epic is work someone is doing now that takes several steps, sessions or parts, with a goal and a «done». One thing to
do, found along the way, is a task, not an epic. Work on one part that fits one branch needs neither.

## Its files

A folder `active-work/<epic>/`, named in a few lowercase hyphenated words, made when the work starts. Its `README.md`:

```
# What the work achieves

## Overview

The goal, why it is needed, what «done» means, and links to the design.

## State

YYYY-MM-DD: where the work stands, each statement checked in its source.

## Next steps

1. The next step first: what to do, in which part, what it waits for.

## Decisions                               (once there is one)

What was settled for this work, by whom and when, so it is not reopened.

## Tasks                                   (once it took one)

- [tasks/<task>.md](tasks/<task>.md): its state.
```

Beside it `log.md`, made with the folder and append-only: a dated line each time the work stops, saying what was done
and how it was checked. Whatever else the work needs lies in the folder too. Other sections are added as they are
needed: who does what, a table of phases or of parts.

**While it runs.** State and Next steps are what anyone reads first: they are rewritten to stay true, never appended to.
History goes to the log. Whoever stops, a person or an agent's session, leaves everything the next one needs in these
files, what was settled only in conversation included. An epic nobody has touched for weeks is a question to its owner:
go on, close it, or turn what is left into tasks.

It reaches the default branch when it is opened and whenever its State changes: on a branch nobody else sees it.

**One session, one stage.** An agent's session that carries a whole epic fills its context and goes on from a summary of
what it was told. So an epic is worked in stages, each something one session can finish and check: a design, one part's
implementation, a release. A session that finishes its stage hands over before it stops:

1. The README holds everything the next stage needs, and the log has its line.
2. The prompt that starts the next stage lies in the epic's folder: what to do, what to read first, what not to do and
   where to stop.
3. Its reply ends with the one line that starts the next session. It goes on into the next stage itself only when the
   person says so.

**Closing it.** Whoever meets its «done» closes it:

1. What stays true moves to where it belongs: a decision that spans parts to `docs/adr/`, a contract to
   `docs/contracts/`, an environment's setup to `docs/environments/`, a way of working to `workflows/` or
   `conventions/`, a fact or a measurement about one part to that part's `docs/`.
2. What is left to do becomes tasks, and what still waits on a task of the epic no longer says so.
3. The folder is deleted; git keeps it. Nothing else outside it links into it.
