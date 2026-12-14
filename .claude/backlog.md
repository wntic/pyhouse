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

### 154. An approach for designing applications and systems, backed by the wiki
**Proposed** (2026-12-12, by the maintainer). The maintainer wants an agreed approach to designing an
application or a system before its specs: agents or skills that work through a design with the person,
and that can query the engineering wiki once it is complete so architectural choices rest on the books
rather than on the model's defaults. An earlier idea of architecture agents or skills was turned down in
pyhouse (*find that record and its reasons first: a quick search of `DECISIONS.md` and `.lab/external`
found none*). The maintainer has since allowed the result to live outside pyhouse: a separate marketplace or
plugin, as long as it is useful.

To answer: what such an approach produces (a design record, contracts, a diagram, see below) and where it
sits relative to `/pyhouse-delivery:spec` and `architecture-choice`. How would an agent on a team member's
machine reach the wiki, given that `qmd` runs on this one? And which design sessions on record would it have
changed?

**Books in the wiki before it starts** (set 2026-12-13; the name is the book's directory in the wiki's
`raw/books/`, and a book is in once its source page reads `status: ingested`, checked as 151 says). The
design part waits for `software-architecture-the-hard-parts`, the book on the question a design asks: one
service or two, who owns the data, a transaction across services. The questions above about what the
approach produces, where it sits and how the wiki is reached need no book and can be answered first.
*On 2026-12-13 it was not started; check again before starting.*

`coupling` waits on this item (D253). It answers the question a design asks — one service or two, a module or
a package, a contract or a shared model — but nothing that designs loads it: design happens in a
meta-repository's sessions, which load no Python skill, and the one load on record came in a batch an
implementer took before writing code. Where this item produces a skill or an agent that designs, it loads
`coupling` and works its three dimensions through each boundary it proposes. The proxy gateway of
2026-12-02, a separate service proposed with no skill loaded and withdrawn the next day, is the first
session to replay with it.

Diagrams are this item's, not a rule of their own (D259). Where the approach draws one in a design file, it uses
Mermaid, the one text notation that renders with no setup on GitHub, the team's GitLab and VS Code, checks it with the
host's renderer, since one that passed a local renderer once broke on the host and came out too wide to read, and
draws what one boundary or one scenario turns on, not the whole system. The lab's review of 2026-12-13 on diagrams
holds the sources.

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

### 158. How a service's documentation is written, kept and divided so it stays true
**Proposed** (2026-12-13, research before any edit). The documentation of the team's services is in
disorder: it is hard to maintain and goes stale fast. Some of this is already known. The team's
meta-repository has a convention on where each kind of text lives, and it forbids a file to state what
changes without anyone editing that file (*check its current text before using it*). The lab's discussion of
2026-11-16 kept as a candidate a second kind of document, "how it works now", which is edited by the change
that alters what it describes and which a spec checks its claims against. It waits until implementations
are seen to forget to update such a description. The meta-repository study of 2026-11-29 found the same
state held in several files at once, and an epic's README that grew to ~50 thousand tokens because its log
lived inside it.

The research: established approaches to technical documentation (kinds of document and which reader each
serves, documentation beside the code, decision records, architecture descriptions, generated reference)
and what keeps each one true: who edits it, in which change, and what check notices it has gone stale.
Record the sources in `.lab/external`. Then hold the findings against the team's repositories: which
documents exist, which have gone stale and how that was noticed. Say for each finding where it belongs:
`delivery` (a change updates what it makes untrue), a skill, the meta-repository's convention, or a
separate plugin (see D258, 154).

A diagram in a file is such a document too (D259): it falls behind the code as prose does, and agents already write
them into decision records and a system map nobody is seen to read again. The research covers them with the rest.

**Close unbuilt if** the staleness on record is already forbidden by a rule the team has and was not
followed, rather than allowed by a missing one.

**Where it stands** (2026-12-14). The research is done; the lab's review of 2026-12-14 on service documentation
holds it. On staleness the close condition is nearly met: what was allowed until 2026-12-07 the meta-repository's
convention now forbids, the breaches since were changes made by someone other than the document's owner, and
delivery's review found the one on record. The gap the catalogue has no rule for is a fact another repository
made false. The maintainer then asked the larger question, which keeps this item open: in what form a service's
documentation is written, kept and divided. The team has only just moved from one decisions file of thousands of
lines to decision records, and its largest documents now restate the code by hand, an API and a page list of two to
three thousand lines each. The lab holds a draft layout beside the review: each kind of document by what keeps it
true, reference from the code, one short explanation per service, how-tos, history. Its core rules rest on books in
the wiki (*Software Engineering at Google*, ch. 10; Evans, ch. 2); the split into kinds, its main principle and its
names do not, and they are what the books below are to settle. Where the result is written, the meta-repository's
convention or the base of 162, is decided then.

**Books in the wiki before it resumes** (set 2026-12-14; a book is in once its source page reads
`status: ingested`, checked as 151 says, under the directory name the wiki gives it). Cyrille Martraire, *Living
Documentation* (2019), on documentation derived from the code and checked against it; and Bhatti, Corleissen,
Lambourne, Nunez and Waterhouse, *Docs for Developers* (2021), on the kinds of document, their maintenance and
retirement. Beside them, as articles rather than books: the Diátaxis site, the C4 model's site and the arc42
documentation. *On 2026-12-14 none was in the wiki's sources; check again before resuming.*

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

Item 154 is the design part of the same base: how an epic goes from a brief to decisions, contracts and specs.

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

### 164. Why the hex test skills do not reach an agent's context
**Proposed** (2026-12-14, by the maintainer, from the test-skill rework). In one team's transcripts from 2026-11-05 to
2026-12-14 (*counts by `"skill": "pyhouse-…:<name>"` in the session files; each load seems recorded about three
times, so read them as ratios*), `test-principles` loaded 609 times, `flat-layered` 93, the hex skills that write code
9 to 18 each — `hex-architecture`, `hex-application`, `hex-domain-model`, `hex-persistence`, `hex-restapi-endpoint` —
`hex-test-restapi-endpoint` 6, and `hex-test-restapi-auth`, `hex-test-integration-setup`,
`hex-test-repository-contract`, `hex-test-app-invariants` and `hex-test-application-handler` none, nor was any of
their files read directly. The plugin is installed and enabled in that repository. It is not for want of work: in the
same period the team's one hex service took 175 commits to its tests, 138 of them adding a test file, and its suite
breaks rules those skills state — a test per route that an anonymous caller gets `401`, with no probe of every
route; a server process started per test.

To answer: why a test written in a hex service loads `test-principles` and not the hex test skill that owns the file.
Candidates to check, not conclusions: the skill listing overrunning its budget, so that hex skills are listed without
the description that would fire them (D205); descriptions that match the code being written but not "write a test
for this route"; the project's instructions naming only "every pyhouse skill whose description matches"; an
implementer told to load the skills a spec names, which name none for tests. Then what would make an agent load them,
and whether the rules that matter belong in `test-principles` instead, where they already reach the agent.

**It worked if** the next count shows the hex test skills loaded in sessions that write a hex service's tests.

**Close unbuilt if** the hex test skills prove not needed for what the agents get wrong: their rules that matter
already sit in `test-principles`.

### 165. Measure what the test fixtures the family skills lay cost per test and per process
**Proposed** (2026-12-14, by the maintainer, from the candidates D260's review left without evidence). D260 made a
process the suite starts run once per test process, the lever that took one suite's pipeline from 76 to 40 minutes.
The same review found other costs a suite may pay on every test or every process, none of them measured:

- `hex-test-integration-setup`: the container graph and the app (`real_app`) built per test; the auth probe taking
  `real_app` per case, though an anonymous caller never reaches the store; `FLUSHDB` on every test that takes
  `container`, whatever store its route reaches.
- `hex-test-app-invariants`: the operation walk building `create_app().openapi()` per case, N+2 builds for N routes.
- Migrations: the up/down/up round trip in `flat-test-integration-setup`'s fixture running in every worker; the
  hex `test_migration_round_trip` running the whole chain twice in the gate, which D260's gate rule may move to a
  scheduled run; Alembic started as a subprocess per worker; a template database cloned per worker instead of
  migrating each.

The work: time each on a suite laid by the skills (`pytest --durations`, setup against call), the team's one hex
service and one flat service first. This is a local test run, not a model batch. A cost that is seconds per test,
or minutes per run, becomes a rule in the owning skill, as D260's did; one in milliseconds closes here. The review
reports are in the lab's test-suite study, `data/2026-12-14-book-lens/`.

**It worked if** a rule it adds takes measurable time off a suite's run on the runner.

**Close unbuilt if** every item measures in milliseconds per test and seconds per run.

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
D247, D248, D249, D250, D251, D252, D253, D254, D255, D256, D259, D260).
