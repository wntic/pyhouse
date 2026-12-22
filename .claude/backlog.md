# Backlog — catalogue edits not yet made

Each entry is **Proposed** (awaiting the maintainer's decision) or **Agreed** (decided, not yet done).
Remove an entry in the change that does it; record the decision in `DECISIONS.md` as usual.

## Proposed

### 151. Review the catalogue's skills against the engineering wiki
**Proposed** (2026-12-12, by the maintainer). The maintainer's engineering wiki (books on architecture, data
and testing, still growing, read-only, searched through `qmd`) is now available. Read it beside each skill,
owner first, for an obligation a book states and the skill lacks, or for a rule a book contradicts. D207
governs what may come in: a book is a lens on the owning skill and never ships, and a point passes its five
filters only when an agent without it is seen to get it wrong. The test skills were reworked in D260. The rest can go a
family at a time, the universal skills first. Every point considered gets a line in the lab, taken or
not.

**It worked if** a change it leads to catches something in generated code that the catalogue let
through before.

**First pass done** (2026-12-22, D265): the universal skills, test skills excepted. What it changed needed no run;
three of the four obligations it found were run and not needed; a compatible change to what outlives a deploy
waits for a project to run it on; three questions for the maintainer. The
families are next; all three books `pyhouse-flat` waited for are in.

**Second pass done** (2026-12-22, D266): the `pyhouse-hex` and `pyhouse-flat` skills, test skills excepted.
What it changed needed no run, the compensation question D265 left open among it; of six obligations it found,
five were run: two earned, written in `hex-restapi-schema` rule 5 and `flat-entrypoint` rule 17, three not earned; the
sixth was closed unrun.

**Closed without a rule** (2026-12-22, D266): K3, a public interface's docstring under the no-comment default; T1,
the image's revision, the build's job under D246; K2, a value the code can choose is not a setting; 5-A2's narrow
form, an explicit timeout on every network client; 3-H1, a child write advancing its root's version, weak like
P1, whose first-pass run was clean. **Still open:** P4, C1, A2 and 4-H4, the compatible change to what outlives a
deploy, wait for a fixture whose store or queue already holds the older shape. 6-F2 written in `flat-entrypoint`
rule 17 (3 of 4 runs).

**Books in the wiki before each family starts** (set 2026-12-13; each name is the book's directory in the
wiki's `raw/books/`, and a book is in once its source page reads `status: ingested`; from the wiki's root,
`grep -l "^raw: raw/books/<directory>/" wiki/sources/*.md | xargs grep '^status:'` prints nothing for a book
not started).
The universal skills and `pyhouse-hex` need nothing more: the Python, design, data and domain-driven
design books they are read against are in. `fluent-python-2nd-edition` and
`python-concurrency-with-asyncio` would add a second pass over the universal skills, not a reason to wait.
`pyhouse-flat` waits for the books on messaging, streams and pipelines its workers and
`at-least-once-delivery` are read against:
`enterprise-integration-patterns-designing-building-and-deploying-messaging-solutions`, `streaming-systems`
and `fundamentals-of-data-engineering`. *On 2026-12-13 none of the three was started; check again before
starting.*

### 157. A catalogue for frontend work, and whether the language-free plugins move out
**Proposed** (2026-12-12, by the maintainer). The team has no frontend developer, yet it writes frontends,
and the maintainer wants a catalogue for that work like pyhouse is for Python. Frontend repositories
already install `pyhouse-delivery`, `pyhouse-git` and `pyhouse-secrets`, which hold in any language. A
frontend catalogue would be the first skills for a second language, and that is the condition D230 set for
reopening the split it closed: the language-free plugins in a marketplace of their own, the Python
skills in another and the frontend skills in a third, each with a name that does not say Python.

To answer, in this order. First: what agents get wrong in the team's frontend code, read from its
repositories and sessions as the Python catalogue was, with the same lessons (generic over sample, a
defect becomes a rule, templates are copied verbatim). Second: which stack the skills bind, and whether
`meta-skill-author` and `QUESTIONS.md` hold for them as written. Third: where the skills live. D230's costs
are the list to settle: the four rules stated for git and Python both, `/pyhouse:setup`'s dependency list,
which part `tools/` goes with, and moving the plugins already installed.

Item 148's count (D255) is evidence for the first question: from 2026-10-12 to 2026-12-13 agents wrote 154 blocks
of three or more comment lines in TypeScript files, with no skill on comments loaded.

**Close unbuilt if** the frontend defects on record are ones the language-free plugins and a project's
own instructions already catch.

### 162. A base for a meta-repository: its skeleton, its schemas and its obligations
**Proposed** (2026-12-13, by the maintainer; reopens what D258 left to wait). The team starts every task in one
meta-repository, and the maintainer wants that approach written down so a new project can start from it. D258 had
the base wait for a second meta-repository, because with one any template copies one application's layout. The
maintainer has no second project and wants the base written now; the risk is answered by sorting what is written,
not by waiting.

Three layers, each judged by the test this repository applies to a template: would most meta-repositories have it?
- **The skeleton**, written as it is: the folders and what each holds — the work in progress, one folder per epic,
  an epic being any unit of work with several steps; the backlog; cross-repository decision records; the index of
  contracts between repositories; the workflows the team agreed on; the conventions; the environments the system
  is assembled in; the manifest of repositories; and the commands that clone them, check the manifest and build
  the backlog's index.
- **The schemas**, written as fields: the manifest's, an epic's entry file's, a backlog task's header, a decision
  record's. Each field says whether it is required, what is optional is shown as optional, and a check refuses a
  field the schema does not name. The team's manifest already works this way and is the model.
- **The content**, kept out: the repositories themselves, the git host, how the team splits work between
  development and operations (in a schema it becomes «who lands this repository's changes», with values the
  project sets), the deploy order, the local runtime, any product's design.

The skeleton holds in both layouts a new project may take: the root of a monorepo whose services build, tag and
deploy apart, or a repository of its own over one repository per service. Only the manifest differs: in a monorepo
it lists the repositories outside it, such as the operations team's; over many it lists them all. Which layout a
new project takes is the team's choice, not the base's; the lab's discussion of 2026-12-13 leans to the monorepo
for one team's new project and says when the choice flips.

How an epic goes from a brief to decisions, contracts and specs stays the team's meta-repository's order (D264).

The draft is checked twice before it ships. First, back onto the team's meta-repository: every line finds what in
that repository fulfils it, or names a gap there or something superfluous here. Second, by an agent that never
saw that repository and lays out a different system from the base alone (an ML pipeline, or a web application of
two services); where it stumbles, or the base tells it something meaningless for that system, the particular
has leaked into the general. The team's layout still moves: its backlog folder replaced the earlier one on
2026-12-07, and nothing at the top level has changed since. A change to it lands in the draft, not in a shipped
plugin.

**Where it lives — to be decided, not assumed.** Weigh whether a plugin inside this marketplace is the rational
home at all. For: the language-free plugins (`pyhouse-git`, `pyhouse-delivery`, `pyhouse-secrets`) already sit
here outside the Python graph, the base would rely on delivery for each change, and one install sets a project up.
Against: the base is about how a team organises work, not about writing Python, and item 157 already asks whether
the language-free plugins move out; a template repository a project is created from, a marketplace of its own, or
the team's meta-repository itself are the alternatives. Say which, and why, before the first file is written.

**It worked if** a new project, or the agent of the second check, gets a working meta-repository from the base with
no line of the team's own content in it, and the team's meta-repository needs no change to satisfy it beyond the
gaps the first check names.

**Close unbuilt if** the first check finds that most of the skeleton and the schemas are particular to the team's
system rather than to how a meta-repository works.

### 163. A row of its own for tests in `/pyhouse-universal:adopt`'s table
**Proposed** (2026-12-13, by the maintainer, from the retro of 2026-12-02 – 12-12). The table the command writes
into a project's instructions file names the git skills by name and covers Python with one row, "every pyhouse
skill whose description matches the code you are writing". In that period every run of `delivery-implementer` that
edited Python loaded a Python skill (26 of 26), and of 14 general-purpose subagents that edited a project's Python
— mostly fixing tests outside `/pyhouse-delivery:implement` — 8 loaded none, while 12 of them loaded
`git-commit-message`. No defect was traced to the skill being missed; most of the cases come from one session.

The smallest change: a row "write, change or fix a test, a flaky one included | `pyhouse-universal:test-principles`",
beside the Python row. Against it: D158 keeps one row for Python so the table does not grow with the catalogue, and
an orchestrator can name the skill in the brief it gives a subagent instead, at no cost to the catalogue. The test
skills this row would point at were reworked in D260.

**It worked if** subagents that fix tests outside `/pyhouse-delivery:implement` load `test-principles` in the next
retro's count.

**Close unbuilt if** the next count shows the misses again with no defect in the tests they wrote.

### 166. Whether a flaky test is first read as a possible defect of the program
**Proposed** (2026-12-14, by the maintainer, from the same review). In an audit of 155 failed jobs across ten
repositories, 44 failures were flaky tests nobody fixed. Of those looked into, three were defects of the program: a
cancelled batch that kept its demand, a report with no page, a quadratic delete plan. The rest were "fixed" with a
longer wait or more slack in the test. *Software Engineering at Google* (ch. 23) reads a flaky test as possibly a
defect first. `test-principles` has reliability rules on waits and deadlines, but no rule says a flaky test is
first read as a defect of the program before the test is made more tolerant.

To answer first: how many of the tests "fixed" by more time hid a defect, and whether a catalogue skill was loaded
in the sessions that fixed them. Only a defect seen this way earns the rule (`meta-skill-author` rule 17).

**It worked if** the next flaky tests agents fix name the program's defect where there is one, rather than only
widening the test's tolerance.

**Close unbuilt if** the tests made more tolerant hid no defect.

## Agreed

Every earlier item has landed or was closed (D130–D178, D191, D192, D195–D198, D201–D210, D212–D214,
D216, D217, D219, D220, D222–D230, D232, D235–D241, D244, D245,
D247, D248, D249, D250, D251, D252, D253, D254, D255, D256, D259, D260, D262, D263,
D264).
