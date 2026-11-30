# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

`pyhouse` is a **Claude Code plugin marketplace**, not a Python project. It has no build system and no
runtime dependencies — only Markdown skills, seven plugin manifests, two hook scripts (`pyhouse-git`'s
`commit-msg` and `pyhouse-secrets`' guard, which has the repository's one test file), and two
maintainer scripts — one checks templates' imports, one measures which skills an agent loads.
The "code" is 53 `SKILL.md` files — 49 that tell an agent
how to write Python services, two that tell it how to commit and branch, and two that tell it how to write the spec a
change is implemented from and what implementing it may change. The Python in them is template content, not executed as part of
anything here.

Most of the contracts below can only be checked by reading, and they are broken silently. One cannot:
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

Two uses, and every rule in it is shaped by serving both.

**Writing.** The catalogue is carried into any Python project — greenfield or brownfield, any domain,
any stack, any scale — and used immediately, without adaptation. A rule that holds only on the project
it was extracted from is worthless here however useful it was there.

**Reviewing.** The same rules are the criteria code is checked against. This is why the two-layer
split is not stylistic: an **obligation** ("one declared transaction owner per callable", "translate the
driver's error at the boundary") is checkable on any codebase, and a **spelling** ("pass
`join_transaction_mode="create_savepoint"`") is checkable only where the stack happens to match, and is
noise everywhere else. A reviewer carrying a vendor's manual reports that an SDK call is malformed,
which is a review of that SDK and not of this style — and the vendor's own tooling does it better.

Both uses give the same test, which is the one to apply before adding or keeping anything: **would this
still be correct, and still be worth writing, if the project that inspired it had used a different
stack, a different layout and a different domain?** If the honest answer is no, it documents a history
rather than a style.

The corollary for anything that reviews: the rules live in the skills, so a review artifact states none
of its own. The one review of a change the catalogue ships, `/pyhouse-delivery:change-review`, asks where
to look rather than what code must be: each finding stands on a concrete failure scenario, and cites a
skill only where one states the obligation the scenario breaks (D187); the `spec-reviewer` that reads a
feature's spec does the same, on two statements that disagree or a scenario (D229). A project's own checks, which the
reviewer reads from `.claude/review-checks.md` at the change's base, are the project's, written by its
owner; the catalogue ships none (D214). The catalogue ships no conformance
audit; the one it had was removed when nothing ran it (D200).

## Commands

```bash
claude plugin marketplace add wntic/pyhouse        # or `add .` to test this checkout locally
claude plugin install pyhouse@pyhouse              # all six, or one: pyhouse-hex, pyhouse-flat, …
```

`/commit` (in `.claude/commands/`) is the repository's own commit flow, and its subject is **this
repository**: step 2 checks the catalogue contract — frontmatter, the placeholder vocabulary, the two
layers, the index counts — because there is no Python here to lint. It calls nothing external.

`/pyhouse-delivery:change-review` (shipped in that plugin, not in `.claude/commands/`) is the other
direction: its subject is a **project that installs the plugin**, in any language. It reviews one change
of such a project for what it breaks — contracts, failure paths, tests — through the `change-reviewer`
subagent, in one find run; it is the review a change goes through before it lands.

`/kickoff` (in `.claude/commands/`) starts a session: it carries why this catalogue exists, the lessons
every change is made under, and points at `.claude/backlog.md` for open work. **When the purpose, the
families, the review setup or the way work is done changes, update `kickoff.md` in the same change;**
an edit agreed but not made goes in `.claude/backlog.md`.

`/review-skills` (in `.claude/commands/`) reviews **this repository's skills**. It runs the
`catalogue-reviewer` subagent (`.claude/agents/`) once per lens and merges the findings; the questions
are in `.claude/review/QUESTIONS.md`.

## Reviewing a change to the catalogue

Every change to a skill is reviewed with `/review-skills` before it is committed, and every agent that
writes or verifies skills is given `.claude/review/QUESTIONS.md`. Earlier rounds checked the skills
against their own format rules and against one sample application, passed skills that were a copy of
that application, and only ever added. So:

- **Generality comes first.** The question is whether most services of the family would have a line —
  judged against the test services in QUESTIONS.md, never against the application a skill came from or
  the one a test generation produced. Format conformance is the last lens, not the review.
- **Deletion is a finding.** A template, tree line or example class most services would not have is
  removed or reduced to a sentence of prose, with the same weight as a fix.
- **A defect becomes a rule, not a template.** When a generated service shows a failure, state the
  obligation without the mechanism. A template is added only when every test service would have that
  file.
- **Templates are checked one at a time.** They are never assembled into one runnable application:
  making them work together is what pulls them into one sample app.
- **Language-level concerns live in universal skills.** Exceptions, typing, logging, packaging and
  naming hold in any Python project; a family skill uses them and never defines a family-wide instance.
- **What is optional is shown as optional.** An HTTP status, a second store, a framework — the template
  shows the obligation and marks the one line that exists only when the option does.
- **Every finding is verified before it reaches the maintainer.** A reviewer who wrote none of them tries
  to refute each against the current files and `DECISIONS.md`. An unverified full review once carried 25
  refutable findings out of 114, most of them undoing recorded decisions the lenses had not read.
- **One recheck, never a loop.** After the findings are applied, only the fix diff is checked, once.
  Re-reading a whole skill each round finds something every time, mostly in the text the last round
  wrote, and the loop never ends.
- **The outcome is kept.** The merge commit body carries the review's outcome line — findings, refuted,
  confirmed, applied — so whether the review earns its cost can be counted.

## Releasing

The catalogue is subject to `python-versioning` like anything else it ships, and its eight version
fields — one per plugin, plus the marketplace — are what that skill calls **members versioning
independently**: each plugin is installed on its own, so each manifest carries its own number, and
they are not expected to match. Read the current numbers from the manifests themselves; this file
does not restate them, because a restated number is the first thing to go stale.

**One bump per plugin per release, never per commit.** A plugin's next number is the strongest change
to it among the commits since the last tag — three `feat` commits in one release are one minor bump,
not three. Bumping as each commit lands inflates the number past what was ever released, and leaves
versions that no tag ever carried.

What moves a plugin's number:

- **Major** — a skill removed or renamed, a rule reversed, or a plugin's prefix set changed. Anything
  that breaks a project already carrying the catalogue.
- **Minor** — a skill added, or an existing one's scope widened. The common case, and what a new skill
  takes: it adds to the surface without changing what is there.
- **Patch** — a correction inside a skill that changes no obligation: a typo, a dead reference, a
  template whose imports did not resolve.

**While a number is below 1.0.0, a major change bumps its minor.** `python-versioning` rule 9: `0.y.z`
withholds the compatibility promise, and reaching 1.0.0 is the act of making it — a decision for the
maintainer, never a consequence of one breaking commit.

The marketplace's own number moves whenever a plugin's does — by a minor when any plugin moved by a
minor or more, by a patch when every plugin that moved only patched — because the tag names it and a
tag is never reused.

**The commit type already decided this.** Commits here are Conventional Commits 1.0.0, whose
`feat` / `fix` / `BREAKING CHANGE` map onto the three rows above, so the next number is read off
the commits since the last tag rather than argued about at release time. `/release` (in
`pyhouse-git`) does that arithmetic and proposes the numbers; cutting one is still the maintainer's
call. The type table and the scope vocabulary are in `.claude/commands/commit.md` step 4; they are
not repeated here.

**Tags are the repository's, not the plugin's.** One artifact ships all seven plugins together, so the
tag names the marketplace version — `v0.4.0`, with the `v` on the tag and never in a manifest. A tag
is immutable: a correction is the next number, never a moved tag.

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
.claude-plugin/marketplace.json          lists the seven plugins
DECISIONS.md                             why things are the way they are, and how to reverse each
CHANGELOG.md                             what each release changed for the plugins' users, drafted by
                                         /release-notes and committed in the release commit
tools/check_template_imports.py          resolves every import in every template (see above)
tools/test_secret_files_hook.py          the cases pyhouse-secrets' hook must allow and refuse
tools/measure_skill_loading.py           runs a fixed set of short prompts through Opus with this
                                         checkout's plugins and reports which skills loaded before
                                         the first write; prompts in skill_prompts.json, starting
                                         projects in skill_fixtures/, raw output to .sources; each
                                         run spends the usage window, so a batch is the maintainer's
                                         call, started small; it asks before it starts (D210, D211)
.claude/review/QUESTIONS.md              the questions a review of a skill answers
.claude/agents/catalogue-reviewer.md     the reviewer, run once per lens by /review-skills
.claude/commands/                        /kickoff, /commit and /review-skills, this repository's own
.claude/backlog.md                       catalogue edits agreed or proposed, not yet made
plugins/pyhouse/                         no skills: depends on the other six and ships /pyhouse:setup,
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
```

Each plugin's manifest is the single file `plugins/<plugin>/.claude-plugin/plugin.json`; `skills/` and
`commands/` sit at the plugin root, beside that directory, never inside it. A skill is
`skills/<skill-name>/SKILL.md` — **the directory name is the skill name** — plus sibling `.md` files
when the body would otherwise run past ~500 lines (only `SKILL.md` is loaded automatically; a sibling
is reached only by an explicit instruction in the body to read it).

## Before writing or editing a skill

Read `plugins/pyhouse-universal/skills/meta-skill-author/SKILL.md` **and** its sibling
`CONVENTIONS.md`. Together they are the authority for the frontmatter contract, the canonical section
order, the four skill shapes, the placeholder vocabulary and the rule-ownership table. The summary
below exists to tell you what you would break, not to replace them.

## The invariants that are easy to break

**Seven plugins, one-way dependency.** The prefix decides the plugin: unprefixed and `meta-*` →
`pyhouse-universal`; `hex-*` → `pyhouse-hex`; `flat-*` → `pyhouse-flat`. Family plugins depend on
`pyhouse-universal`, so a `hex-*`/`flat-*` skill may reference a universal skill freely. A universal
skill may name a family skill only as an *example* and must still read correctly with that plugin
absent — `pyhouse-universal` has to be installable alone. Hex↔flat references are expected to dangle
(the families are mutually exclusive) and must therefore name the plugin: "`flat-layered`, in the
`pyhouse-flat` plugin". A cross-family reference that carries a rule the referrer *needs* is a defect.

`git-*` → `pyhouse-git`, which stands outside that graph: it depends on nothing and no skill plugin
depends on it, because it is installed in repositories of any language. A `git-*` skill may name a
catalogue skill only as an example and must read correctly with it absent. Since neither side can require the other, a
rule both need is stated in both, worded to agree. There are four instances: a commit which is not a
release does not touch the version, stated by `git-commit-message` from the commit's side and by
`python-versioning` from the number's; and below 1.0.0 a break bumps the minor, stated by
`git-commit-message` beside its type table and by `python-versioning` rule 9; and a release note is
written for the user deciding whether to upgrade — what changed for them, what a break asks, what is
deprecated — never generated from the commit log, stated by `/release-notes` and by `python-versioning`
rule 15; and a tag names exactly one released thing — `<member>-v<version>` per member released
separately, one `v<version>` naming an aggregate where one artifact ships every member, the aggregate
moving by a minor if any member moved by a minor or more and by a patch if every member that moved only
patched — stated by `/release` and by `python-versioning` rule 13. None is a duplicate to delete.

`delivery-*` → `pyhouse-delivery`, which holds how one change is delivered — its spec and its
implementation — rather than how its code is written, in a repository of any language. It also holds the
review a change goes through before it lands, with or without a spec. It depends on nothing: it may name
a Python skill or a `git-*` skill only as an example, and must read correctly with it absent, and no
other skill plugin depends on it. The two rules it shares with a Python skill are stated in both, worded
to agree: a fix's regression test is seen to fail on the code being fixed (`delivery-spec` rule 2,
`test-principles` *A defect's test*), and a test asserts the result so that a wrong one fails
(`delivery-implementer`, `test-principles` *Assert strength*). Neither is a duplicate to delete.

`pyhouse-secrets` holds no skill: only a PreToolUse hook that refuses an agent reading a file of secrets
or destroying one, and never refuses naming one (D208). Like `pyhouse-git` it stands outside the graph,
since dotenv files are not Python's: it depends on nothing, and no skill or skill plugin may require
it, so a rule about secrets that a skill needs is stated in that skill and must read correctly with the
hook absent. It refuses by default; the plugin's `mode` option set to `log` only records (D221). `python3` runs it, and
`tools/test_secret_files_hook.py` holds the cases it must allow and refuse — run it after any change to
the hook.

`pyhouse` sits above all six: it depends on each and nothing depends on it, so it may require any of
them and none of them may name it. It holds **no skill and no rule** — only the dependency list that
makes the whole catalogue one install, and `/pyhouse:setup`, which runs the other plugins' setup
commands in order and does none of their work itself. A rule or a step written into it is a second copy
of one its owner already states; it goes in the owning plugin's command instead, and `/pyhouse:setup`
calls that. Its one step of its own raises the skill-listing budget, which only the whole catalogue
overruns, so no other plugin can own it (D205).

**Principle and binding stay separate.** `## Rules` states obligations that survive swapping the
library ("translate the driver's integrity error at the repository boundary"), never mechanisms
("catch `IntegrityError`"). `## Template(s)` carries exactly one stack and its heading names it
(`## Template — SQLAlchemy Core`). Alternatives get 1–3 bullets under `## Other bindings` — never a
second full template; if one is really needed, it is a sibling skill.

**A rule lives in exactly one skill.** The ownership table in `meta-skill-author` assigns naming,
typing/logging, packaging, the error catalogue, data access, boundaries, testing and the architecture choice to
specific owners. Everything else points at the owner. Before replacing a restatement with a pointer,
open the owner and confirm the rule is actually there — a pointer to a rule that was never written is
invisible.

**`description` decides whether a skill fires.** Claude Code matches it against the work at hand and
truncates it from the end at 1,536 characters; `when_to_use` is not used. It opens `Use when …`,
trigger first, one paragraph, no bare `: ` (a colon-plus-space breaks the YAML parse and the skill
silently stops auto-firing), no application-specific names. `paths` narrows auto-activation,
so it globs a layer directory prefixed `**/` (`**/domain/**`) and never appears on a universal skill or
on `architecture-choice`, which must fire on a greenfield tree.

**Placeholders only.** `Foo`/`Bar` aggregates (`Baz` a third, held by a different kind of store), `Qux` an external system the service calls, `myapp` a distribution's own package, `myschema` a
shared library several distributions depend on, `myrepo` the repository root, `myframework` a framework a
rule is about *wrapping*. No placeholder asserts a repository shape — one distribution and no
`myschema` is the ordinary case. Real role, tenant, bucket, queue, database or product names are
banned in every spelling including SCREAMING env-var prefixes. Technology names (`postgres`, `redis`,
`jwt`, `s3`, `dishka`) stay concrete on purpose, except one a rule is about wrapping.

## Source material is evidence, never a model to copy

When the user supplies source code, a repository, a config or any other material as the basis for a
new skill or an extension to an existing one, **that material is a case study, not a subject**. Read it
to find the rule it obeys or violates, then write the rule and forget where it came from. Specifically:

- **Do not carry its names across.** Not its aggregates, services, packages, tables, queues, buckets,
  env-var prefixes, roles or tenants, in any spelling. Map every one onto the placeholder vocabulary
  before a line is written; a name with no placeholder to map onto earns a new row in the
  `CONVENTIONS.md` table, not an exception.
- **Do not reference the project.** No "as in the crawler service", no allusion to its team, its
  history or its layout. A reader outside that project must not be able to tell it existed.
- **Do not let its technology set the scope.** That a sample happens to use a given library, broker,
  framework or vendor SDK is a fact about the sample, never a reason for a skill, a section, a rule or
  a hard stop to exist. The obligation comes first; the technology appears only as the one binding
  under `## Template(s)`, named in the heading, with the alternatives acknowledged under
  `## Other bindings`.

The test before adding anything sourced this way: **would this still be worth writing if the material
had used a different stack?** If the answer is no, the skill is documenting someone's dependency
choice. If yes, but the shape changes, write the version that survives the swap.

**A book is such material, and so is a skill generated from one.** It never ships; it is read beside the
owning skill for an obligation the book states and the owner lacks, and a fragment reaches a skill only
past the five filters D207 records — the last being that an agent without the rule is seen to get it
wrong.

**The one instance is fully unwound.** Two skills in the flat family existed only because the
originating source used a particular durable-execution engine. They are gone, and so is the engine:
their obligations are stack-independent rules in `flat-entrypoint` and `flat-test-entrypoint`, each
in a subsection of `## Rules` that applies only once an engine has been earned; no hard stop repeats
them, since a rule governs each. The vendor's spelling of them survived for a while as a sibling binding
file and no longer does — it was a vendor manual the model already knows, standing where the rules only
this catalogue can supply have to be, and at 648 lines it was 22% of the plugin. That is what unwinding
a technology-shaped skill looks like at the end — the rules stay and the vendor leaves entirely. Do not
re-set the precedent by adding another.

`python-style` was the other item and is done: the two bullets that named a DI library and a UUID
package in prose are gone, and its validation-constraint rule is stated as an obligation with the
library named once as an example. The two library names it kept — a structured logger, and a driver
exception in a logging example — left with logging for `python-logging`, which names the logger's
library in the sentence that introduces its one example and uses a driver exception only in the code
example beside its log-once rule, which reads without it.

## Two indexes, kept in step by hand

A skill's coverage is stated in its own frontmatter, and two files restate it:

- `plugins/pyhouse-universal/skills/README.md` — the shipped catalogue index (grouped by family, with
  counts in every heading).
- `plugins/pyhouse-universal/skills/meta-skill-author/CONVENTIONS.md` — the `## Index` section, one
  disambiguating line per skill.

`meta-skill-author` describes both as generated output and says to run "the index generator". **No
such generator exists in this repository yet**, so today both are edited by hand. Adding, renaming or
rescoping a skill means updating both, plus the counts in their headings and in the packaging table,
plus the top-level `README.md` — the counts are load-bearing and go stale first.
