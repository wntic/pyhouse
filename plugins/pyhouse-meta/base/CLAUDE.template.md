# <The system's name>

<What the system does and for whom, in one or two sentences.> Every task on it starts in this repository, which holds
what concerns the system as a whole: its parts, its contracts, its decisions and the work in progress.
<Where the application's code lives: "The code lives here too, each part in its folder" or "The code lives in
repositories of its own, cloned into `repos/`".>

## Where things are

| What | Where |
| --- | --- |
| The parts: what each is, where it lives, its commands, who lands its changes | `parts.toml` |
| How the parts connect: flows, stores, known gaps | `docs/system-map.md` |
| What one part relies on in another | `docs/contracts/README.md` |
| Decisions that span parts | `docs/adr/` |
| Where the system runs, and the rules there | `docs/environments/README.md` |
| Work in progress, one folder per epic | `active-work/` |
| Tasks nobody has taken, one file each | `backlog/` |
| How the work goes: epics, tasks, decisions, a change and its worktree | `workflows/` |
| How texts are written, and what an agent's prompt says | `conventions/` |

This map can be wrong. Check a path, a command or a branch in its source before relying on it, and correct the map in
the same change.

## Working here

- Before reading anything here to work from it, and again before editing a file others edit, get current
  ([workflows/changes](workflows/changes.md), "Getting current").
- Every change is made on a branch of its own, in a worktree where others work on this machine too:
  `scripts/workspace.py worktree <branch> [part]` ([workflows/changes](workflows/changes.md)).
- Work on a part follows that part's own `CLAUDE.md`, where it has one: read it before the first edit, wherever the
  session started.
- `scripts/workspace.py check` passes before a commit here.

## Where a decision goes

- It concerns one part: where that part keeps its decisions (`docs` in `parts.toml`); where it keeps none yet, its own
  `docs/adr/`.
- It changes a contract between parts, or needs changes in more than one: `docs/adr/` here
  ([workflows/decisions](workflows/decisions.md)).
- Any change to a contract updates `docs/contracts/README.md` as part of the same work.

## Rules

- Never read or print a file of secrets, and never remove or overwrite one but a copy in a worktree of yours; name its
  keys only.
- An environment this session did not start belongs to the people using it: stop, restart, recreate or remove nothing
  there without their agreement, and check what owns a thing before removing it, since a name alone misleads.
<What costs money to call or may only be read, by name; leave the line out where nothing does.>
