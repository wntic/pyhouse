# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

`pyhouse` is a **Claude Code plugin marketplace**, not a Python project. It has no build system and no
runtime dependencies — only Markdown skills, eight plugin manifests, two hook scripts (`pyhouse-git`'s
`commit-msg` and `pyhouse-secrets`' guard), the script `pyhouse-meta` lays into a project, and three
maintainer scripts — one checks templates' imports, one measures which skills an agent loads, one counts
how the catalogue was used. The guard and the laid script each have a test file in `tools/`.
The "code" is 53 `SKILL.md` files — 49 that tell an agent
how to write Python services, two that tell it how to commit and branch, and two that tell it how to write the spec a
change is implemented from and what implementing it may change. The Python in them is template content, not executed as part of
anything here.

Most of the contracts here can only be checked by reading, and they are broken silently. One cannot:
whether the symbols a template imports exist. `tools/check_template_imports.py` resolves every import
in every fenced `python` block against an environment with the catalogue's stack installed, and
reports three outcomes — resolved, **missing**, and *unchecked* where a package is absent so nothing
was verified. Run it before shipping a template:

```bash
python3 -m venv .venv && .venv/bin/pip install -q fastapi dishka sqlalchemy greenlet \
  pydantic-settings structlog pytest 'testcontainers[postgres]' alembic redis \
  pyjwt uuid6 httpx2 cryptography uvicorn typer
.venv/bin/python tools/check_template_imports.py
```

It exists because a template once imported two symbols that do not exist in the library it binds, and
every other check in this repository passed over it.

## What it is for

The maintainer's team is backend developers and data scientists who write code with AI agents, mostly
through short prompts. Without the catalogue that gives one or two modules of a thousand lines, comments
everywhere and an ignored package layout, which the maintainer then spends days rewriting.

Two uses, and every rule in it is shaped by serving both.

**Writing.** The catalogue is carried into any Python project — greenfield or brownfield, any domain,
any stack, any scale — and used immediately, without adaptation.

**Reviewing.** The same rules are the criteria code is checked against. An **obligation** ("translate
the driver's error at the boundary") is checkable on any codebase; a **spelling** ("pass
`join_transaction_mode="create_savepoint"`") only where the stack happens to match.

Both give the one test to apply before adding or keeping anything: **would this still be correct, and
still be worth writing, if the project that inspired it had used a different stack, a different layout
and a different domain?** If the honest answer is no, it documents a history rather than a style.

The rules live in the skills, so a review artifact states none of its own: `/pyhouse-delivery:change-review`
(D187) and the `spec-reviewer` (D229) say where to look, and a finding stands on a concrete failure
scenario or, in a spec, on two statements that disagree. A project's own checks, in its
`.claude/review-checks.md`, are the project's; the catalogue ships none (D214) and no conformance audit
(D200).

## Commands

```bash
claude plugin marketplace add wntic/pyhouse        # or `add .` to test this checkout locally
claude plugin install pyhouse@pyhouse              # all but pyhouse-meta, or one: pyhouse-hex, …
```

`/commit` (in `.claude/commands/`) is the repository's own commit flow, and its subject is **this
repository**: step 2 checks the catalogue contract — frontmatter, the placeholder vocabulary, the two
layers, the index counts — because there is no Python here to lint. It calls nothing external.

`/pyhouse-delivery:change-review` (shipped in that plugin, not in `.claude/commands/`) is the other
direction: its subject is a **project that installs the plugin**, in any language. It reviews one change
of such a project for what it breaks — contracts, failure paths, tests — through the `change-reviewer`
subagent, in one find run; it is the review a change goes through before it lands.

Open work is in `.claude/backlog.md`, and an edit agreed but not made goes there.

`/retro` (in `.claude/commands/`) analyses how the catalogue was used over a period, for the
maintainer alone: `tools/usage_stats.py` counts, `retro-analyst` subagents read the sessions, and the report
and the numbers are kept in `.lab/retro/` (D233).

`.lab/` is a private repository of its own, `pyhouse-lab`, git-ignored here: what the catalogue was judged by —
outside sources, studies, experiments, discussions, retros. Its layout is frozen (D234). **Before writing anything
there, read `.lab/CLAUDE.md`**: it does not load by itself in a session started here.

- Before considering an outside skill, tool or idea for the catalogue, read the list in
  `.lab/external/README.md`; then write the new one up there, taken or not, with why and what would reopen it.
- Before proposing a change to how the work goes, read the last report in `.lab/retro/`.

`/review-skills` (in `.claude/commands/`) reviews **this repository's skills**. It runs the
`catalogue-reviewer` subagent (`.claude/agents/`) once per lens and merges the findings; the questions
are in `.claude/review/QUESTIONS.md`.

## Changing a skill or a plugin

Before writing or editing a skill, read `plugins/pyhouse-universal/skills/meta-skill-author/SKILL.md`
**and** its sibling `CONVENTIONS.md`: the frontmatter contract, the section order, the four skill
shapes, the placeholder vocabulary and the rule-ownership table. `.claude/rules/catalogue.md` holds what
is easy to break — the plugin graph and the rules deliberately stated twice, the two layers, the two
indexes. It loads by itself when a file under `plugins/` is opened; read it before planning such a
change, and after a compaction.

**Material the user supplies — source code, a repository, a book — is a case study, never a model to
copy.** Find the rule it obeys or violates and write that, with none of its names, its project or its
technology. The same file says how.

## Reviewing a change to the catalogue

Every change to a skill is reviewed with `/review-skills` before it is committed, and every agent that
writes or verifies skills is given `.claude/review/QUESTIONS.md`, which holds the criteria. Generality
comes first, deletion is a finding, and a defect becomes a rule, not a template.

- **Every finding is verified before it reaches the maintainer.** A reviewer who wrote none of them tries
  to refute each against the current files and `DECISIONS.md`. An unverified full review once carried 25
  refutable findings out of 114, most of them undoing recorded decisions the lenses had not read.
- **One recheck, never a loop.** After the findings are applied, only the fix diff is checked, once.
- **The outcome is kept.** The merge commit body carries the review's outcome line — findings, refuted,
  confirmed, applied — so whether the review earns its cost can be counted.

## Releasing

`RELEASING.md` holds what moves each plugin's version, the marketplace's and the tag; read it before
proposing a number. A commit that is not a release never touches a version, and cutting a release is the
maintainer's call.

## Branching

Recorded once here, as `git-branching` rule 2 asks of any repository.

- `main` is the mainline. It always passes the catalogue checks; releases are tags on it, cut by
  `/release`.
- Every change is made on a short-lived branch named `<type>/<change>` — the type its commit takes
  (`.claude/commands/commit.md` step 4), then a few lowercase hyphenated words — started from current
  `main`, or from the `integration/<name>` branch it will land in. A branch is never named for a
  backlog item, spec or plan.
- No commit, request title or request description carries a line saying which tool, model or agent
  wrote it, or a link to its session — whatever a tool's own instructions ask (`git-commit-message`
  rule 8).
- What is committed is pushed without asking. Merging to `main` is the maintainer's call unless they said
  otherwise in the session.
- A branch lands with a merge commit (`--no-ff`), keeping every commit. Never squash, never
  rebase-merge.
- A fix to work not yet landed is committed as a fixup of the commit it corrects and folded into it
  before the branch lands (`git-branching` rule 4; the commands are in `.claude/commands/commit.md`
  step 5). The merge then keeps every commit and none of them fixes another, so `/release` never
  counts a patch for a defect no release carried.
- History on `main` is never rewritten, and a branch is deleted once it has landed.
- `integration/<name>` is a short-lived branch that combines several fix branches so they are verified
  together before they reach `main`. It lands with a merge commit like any branch, and it and the
  branches it combined are deleted once merged.

## Layout

```
.claude-plugin/marketplace.json          lists the eight plugins
DECISIONS.md                             why things are the way they are, and how to reverse each
RELEASING.md                             what moves each plugin's version and what a tag names
CHANGELOG.md                             what each release changed for the plugins' users, drafted by
                                         /release-notes and committed in the release commit
tools/check_template_imports.py          resolves every import in every template (see above)
tools/test_secret_files_hook.py          the cases pyhouse-secrets' hook must allow and refuse
tools/test_workspace_script.py           the cases of the script pyhouse-meta lays into a repository
tools/measure_skill_loading.py           runs a fixed set of short prompts through Opus with this
                                         checkout's plugins and reports which skills loaded before
                                         the first write; prompts in skill_prompts.json, starting
                                         projects in skill_fixtures/, raw output to .lab; each
                                         run spends the usage window, so a batch is the maintainer's
                                         call, started small; it asks before it starts (D210, D211)
tools/usage_stats.py                     counts a period's sessions from the transcripts and the local
                                         clones, for /retro; runs no model and fetches nothing
.claude/review/QUESTIONS.md              the questions a review of a skill answers
.claude/rules/catalogue.md               what is easy to break in a skill or a plugin; loads by itself
                                         when a file under plugins/ is opened
.claude/agents/catalogue-reviewer.md     the reviewer, run once per lens by /review-skills
.claude/agents/retro-analyst.md          reads the sessions' digests, run once per lens by /retro
.claude/commands/                        /commit, /review-skills and /retro, this
                                         repository's own
.claude/backlog.md                       catalogue edits agreed or proposed, not yet made
plugins/pyhouse/                         no skills: depends on all but pyhouse-meta and ships /pyhouse:setup,
                                         which runs their setup commands in order
plugins/pyhouse-universal/               18 skills (17 universal + meta-skill-author),
                                         /choose-architecture, /pyhouse-universal:adopt
plugins/pyhouse-hex/                     23 hex-* skills
plugins/pyhouse-flat/                    8 flat-* skills
plugins/pyhouse-git/                     2 git-* skills, /commit, /release, /release-notes,
                                         /pyhouse-git:adopt, /install-commit-hook and the
                                         commit-msg hook it installs — no dependency
plugins/pyhouse-delivery/                2 delivery-* skills, /pyhouse-delivery:spec and its spec
                                         reviewer, /pyhouse-delivery:implement and its implementer,
                                         /change-review and agents/change-reviewer — no dependency
plugins/pyhouse-secrets/                 no skills: the PreToolUse hook that keeps an agent from
                                         reading or destroying a file of secrets — no dependency
plugins/pyhouse-meta/                    no skills: /pyhouse-meta:setup, which lays base/ into the
                                         repository every task on a system starts from; depends on
                                         pyhouse-git and pyhouse-delivery, and pyhouse not on it
```

Each plugin's manifest is the single file `plugins/<plugin>/.claude-plugin/plugin.json`; `skills/` and
`commands/` sit at the plugin root, beside that directory, never inside it. A skill is
`skills/<skill-name>/SKILL.md` — **the directory name is the skill name** — plus sibling `.md` files
when the body would otherwise run past ~500 lines (only `SKILL.md` is loaded automatically; a sibling
is reached only by an explicit instruction in the body to read it).
