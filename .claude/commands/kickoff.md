---
description: Start a session on this repository with its purpose, the lessons that shape every change, the current state and the open work already in view
---

Get oriented before doing anything else. Read, in this order:

1. `CLAUDE.md` — what the repository is, branching and review — and `.claude/rules/catalogue.md`, the
   invariants of its skills and plugins. `RELEASING.md` is read when a release is in question.
2. `.claude/review/QUESTIONS.md` — the criteria every change to a skill is reviewed by.
3. `.claude/backlog.md` — edits already agreed or proposed and not yet made.
4. `git log --oneline -15` and `git status` — what landed last and whether anything is in flight.

Then reply with three to five lines: where the repository stands, what is open in the backlog, and
anything in flight. Ask what to work on. Change nothing until the maintainer answers.

## Why this catalogue exists

The maintainer's team is backend developers and data scientists. Everyone writes code with AI agents,
mostly through short prompts with no skills loaded, and the result is the same every time: a service
that is one or two modules of a thousand lines, comments everywhere, a package layout ignored even
where one was asked for. The maintainer, a backend engineer, then spends days rewriting it.

The catalogue is the fix: skills an agent loads so that the code it writes is clean from the start —
the right layout, small modules, one owner per concern. It serves the data scientists and the
maintainer alike: someone who can write the code still wants to prompt in two sentences and get the
structure right. The same skills are the criteria code is reviewed against, by hand;
`/pyhouse-delivery:change-review` reviews each change for what it breaks before it lands, citing a
skill where a failure breaks an obligation one states (D187), and answering a project's own checks
from `.claude/review-checks.md` where it keeps them (D214). No conformance audit ships (D200).

Two architecture families exist because two kinds of service exist: hexagonal for a service with
business rules of its own, flat for workers, ingest, ETL and glue with no rules to protect. The
universal plugin holds what binds any Python project, including a library or a CLI tool.
`pyhouse-delivery` holds how one change is delivered rather than how its code is written: the spec it is
implemented from, its claims about today's system checked before any code exists and a feature's spec
read by an agent that did not write it (D229), and its implementation — tests from the spec before the
code, the gate, one review, one round of fixes — whose every edit to what is frozen is caught by a
diff. The review ships there too, for a change with or without a spec; the
plugin holds in a repository of any language and depends on nothing (D226). `pyhouse-secrets` holds no
skill: its hook keeps an agent from reading or destroying a file of secrets, in a repository of any
language, while it may still name, check, load and copy one (D208). `pyhouse-ops` holds how a service is
built, published, deployed and run — its pipeline, its deploy, its deployment package and what it owes
its platform — in a repository of any language, and depends on nothing (D242). One more plugin, `pyhouse`, holds no
skill: it installs the others and sets a repository up for them with `/pyhouse:setup`, so adopting the
catalogue is one install and one command; the command's one step of its own raises the skill-listing
budget the whole catalogue overruns.

The catalogue is written for Claude Code alone: its plugins, commands and skill frontmatter are Claude
Code's, and nothing is added to serve another agent.

## The lessons every change is made under

- **An agent copies templates and skeletons verbatim** — names, comments, constants, package sets.
  A line in a template is a line in every project that uses it.
- **Generic over sample.** Much of the catalogue was first written from one real application, and
  review rounds kept passing it because they checked the skills against their own format rules and
  against that application. Most services of the family must have a line for it to belong in a
  template; everything else is one sentence of prose or nothing.
- **A defect becomes a rule, not a template.** A failure seen in one generated service is stated as an
  obligation without the mechanism. Reviews only ever added until deletion became a finding. A rule a
  change adds names the defect seen, or the run of an agent without it, that shows it is needed (D232).
- **Language-level concerns live in universal skills**; a family skill uses them and defines no
  family-wide instance. What is optional is shown as optional.
- **Judge by outcome.** The real test is what an agent builds from a short prompt with the skills
  installed — not whether the skills conform to their own format. `tools/measure_skill_loading.py`
  runs a fixed prompt set and reports which skills loaded before the first write; what the code looks
  like is still read by a person.

## How work is done here

An outside skill, tool or idea considered for the catalogue is written up in `.lab/external/`, with a
row in its `README.md` — taken or not, why, and what would reopen it — and that list is read before
considering another. How the catalogue was used, week by week, and what it showed is in `.lab/retro/`,
written by `/retro`; its last report is read before a change is proposed on how the work goes.

Each change goes on its own branch and lands with a merge commit, as `CLAUDE.md` records. Every change
to a skill is reviewed with `/review-skills` before it is committed; every agent that writes or reviews
skills is given `QUESTIONS.md`. Its findings are verified before they are shown, rechecked once on the
fix diff after they are applied, and the outcome line goes in the merge commit body. Commit after each verified step; a fix to a commit the branch already
carries is a fixup, folded into it before the branch lands. Merging to `main`, pushing and cutting
a release are the maintainer's call unless they said otherwise in this session.

## Keeping this command true

When the purpose, the families, the review setup or the way work is done changes, update this file in
the same change. Open work goes in `.claude/backlog.md`, not here.
