---
description: Lay the base of a meta-repository into this repository, new or existing — the manifest of the system's parts, the folders for its map, contracts, decisions, environments, epics and tasks, how each is written, and the script that checks them — or, where it is already laid, show what differs from this plugin's version
argument-hint: "[nothing, or monorepo | separate — where the application's code lives]"
---

Lay `${CLAUDE_PLUGIN_ROOT}/base/` into the current repository, so that every task on a system of several
parts starts from one place. Nothing that is already there is overwritten without the person's yes.

What is laid belongs to the project from then on, and it edits the texts as it likes. The one exception is
`scripts/workspace.py`, which stays as this plugin ships it so that a later version can replace it. The script reads
the names of files, headings, fields and statuses, so those stay in English as the base has them, whatever language
the text around them is in.

## 1. Check the ground

- Not a git repository (`git rev-parse --git-dir` fails) → offer `git init`, and stop if the person declines.
- `parts.toml` and `scripts/workspace.py` are both there → the base is already laid: go to *Running it again*.
- `python3 --version` older than 3.11 → say that the script needs 3.11 or later, for everyone who runs it and
  for CI, and ask whether to go on.
- A system with one part, and no other expected → say that the base earns nothing there, since one repository
  already holds its own decisions and tasks, and ask whether to go on.

## 2. Settle what only the person knows

Look first, then ask in one message, each question with what you found:

- **Where the application's code lives**, unless `$ARGUMENTS` says. In this repository (a monorepo) suits one
  team whose changes often cross parts. Repositories of their own suit parts that other teams or systems
  consume, that differ in who may see them, or that several teams own firmly; they also suit a system that
  already lives that way. A system may mix the two.
- **The parts**: for each, its name, what it is, and its folder or its repository's remote. In a monorepo,
  propose the folders that build or release on their own. Parts someone else owns count too, where a change to
  the system reaches them: an infrastructure repository, a data warehouse's schema.
- **Who lands changes** to each part, only where it is not this team.
- **Whether tasks live in a tracker**, and whether the larger pieces of work are followed there too. What the
  tracker holds is not laid here: two lists of the same work disagree.

## 3. Lay the files

Copy from `${CLAUDE_PLUGIN_ROOT}/base/` to the same path, except:

| In the base | In the repository |
|---|---|
| `CLAUDE.template.md` | `CLAUDE.md`; where one exists, add its opening paragraph and the sections it lacks, and under a heading both have, the lines it lacks; change nothing it says |
| `README.template.md` | `README.md`; where one exists, add *Set up* and *Where to look* if it lacks them |
| `gitignore` | `.gitignore`; where one exists, append the lines it lacks, the *Secrets* block whole and in its order, then the repository's own `!` lines for such files again after it, since a later line undoes an earlier exception |
| `scripts/workspace.py` | the same path, unchanged, with its executable bit set |

- A file that already exists at any other path is shown beside the base's and the person chooses.
- **Decision records the repository already has** are history and are not rewritten to this form. Numbered ones move to
  `docs/adr/` renamed `NNNN-<name>.md`, their text as it is but for relative links, corrected to the new place, with
  `records_from` in `parts.toml` set to the first number of the new form. Others stay where they are, and `CLAUDE.md`
  names the folder as the older ones. The person decides either.
- An existing `.gitignore` line that would hide a part's folder or the base's own files is named to the person:
  `git check-ignore -v <path>` on each shows it.
- **Files git already tracks that this `.gitignore` would hide**: `git ls-files -c -i -X
  "${CLAUDE_PLUGIN_ROOT}/base/gitignore"`, run from the repository's root, lists them. A dotenv file among them means the
  project commits its defaults: ask which hold secrets before appending the *Secrets* block. One that holds none gets
  a `!` line after the block with its path from the root, `!/web/.env`: a bare `!.env` lets every part's through. One
  that does stays tracked whatever `.gitignore` says: tell the person, and that its values need replacing.
- Create `docs/adr/` and, unless tasks live in a tracker, `backlog/`.
- **Tasks in a tracker**: leave out `backlog/` and `workflows/tasks.md`. **Larger work there too**: leave out
  `active-work/` and `workflows/epics.md` as well. Then name the tracker wherever the other texts name what was left
  out: `grep -rnE 'backlog|active-work|epics?|tasks?\b' --include='*.md'` over the files
  laid finds them, and `grep -rn 'work in progress'` the two openings that promise it. Where only the tasks are in the
  tracker, take the *Tasks* section out of `workflows/epics.md` too: an epic links its tasks there.

## 4. Fill in what is known

- `parts.toml`: the parts settled in step 2, each with its role and where it lives, and this repository's own default
  branch. Then `scripts/workspace.py clone`, and their commands and documents read from the parts themselves. Write only
  what you saw; leave a field out rather than guess it. A library only one part uses, released with it, is not a part:
  it is named in that part's `notes`.
- Every `<…>` in `CLAUDE.md`, `README.md` and `docs/system-map.md`: from the code and from what the person said. What
  is not known is asked once, and where it stays unknown the line or the section is removed, not left as a
  placeholder.
- `docs/contracts/README.md` and `docs/environments/README.md`: a row for each contract and environment you can
  point at in the code or its configuration. An empty table is right for a system that has none yet.

## 5. Bring in the rest of the workflow

These own what the base does not restate. Offer each, and run it only on a yes:

- `/pyhouse-git:adopt` records how a change branches, lands and is committed.
- `/pyhouse-delivery:spec`, `/pyhouse-delivery:implement` and `/pyhouse-delivery:change-review` need no setup; name
  them as how one change to one part is made.
- `pyhouse-secrets`, where it is not installed: its hook enforces the rule on files of secrets that `CLAUDE.md`
  states.

## 6. Prove it holds

```
scripts/workspace.py index
scripts/workspace.py check
grep -n '<' CLAUDE.md README.md docs/system-map.md parts.toml
```

Correct what `check` marks `!`; a `?` marks a field that is the project's own or misspelt. A part it lists as not
cloned was not checked: say so. The last command finds a placeholder left unfilled, which `check` does not see;
`<branch>` in a command and the comments of `parts.toml` are the base's own. Where the repository has one command
everyone runs before a change lands, offer to have it run `check` too.

Report the files written, those left as they were, each value and where it came from, and what is still
unknown. Leave everything uncommitted unless the person asks, and say that it has to be committed on the default
branch, and pushed, before the first worktree is made: a worktree starts from there.

## Running it again

- **`scripts/workspace.py`** differs from the base's → show the diff and say what the new version changes. `git log --
  scripts/workspace.py` tells the project's own edits, commits after the one that laid it, from the plugin's: say which
  of them would be lost. Replace it only on a yes, then run `check`: a
  new version may refuse a form the old one let through.
- **The texts** are the project's. Compare them with the base's and list, in a line each, what the base now says
  that the project's text neither says nor contradicts. Add only what the person picks.
- **Folders and files** the base has and the repository lacks: name them, and lay those the person wants.
