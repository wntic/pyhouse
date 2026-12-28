# Tasks

A task is one thing someone has to do, found along the way: a change, a request, a check. It waits in `backlog/` until
someone takes it, and is deleted when it is done.

## The file

`backlog/<task>.md`, named in a few lowercase hyphenated words. Folders under `backlog/` are the project's choice:
nothing depends on them.

```
# What to do, in a few words

- Kind: fix | feature | docs | ask | decision | operation | idea, or the project's own
- Who: who can do it, a role or a name
- Since: YYYY-MM-DD
- Parts: the parts it changes, by their names in parts.toml, in the order the steps go
- Where: the file, table or setting, where that is known
- Source: where it was found, where that helps
- Waits on: [another task](another-task.md)

Why, what happens if it is not done, and what is known so far.
```

Kind, Who and Since are always there; a field with nothing to say is left out. The project may add fields of its
own: `check` names them and does not refuse them.

- **Kind**: `ask`, a request to someone else, whose text says when it was sent and what they answered; `decision`, what
  waits on someone's choice; `operation`, a person's action on a running environment; `idea`, optional work with no
  date. The rest say what they are.
- Work done in one go is one task with its steps, whatever parts it spans. Work that only depends on another is a task
  of its own that waits on it.
- A task holds what someone else needs to act on it, never a path outside git.

**Taking one.** If it fits one change, do it and delete its file as part of the same work. If it needs more, it becomes
an [epic](epics.md), or part of one: move the file into the epic's `tasks/`, never copy it, and correct the links to it
and in it. A task found done or no longer true is deleted, and so is the line of a task that waited on it.

`backlog/README.md` is generated: run `scripts/workspace.py index` in the change that adds, edits or removes a task.
