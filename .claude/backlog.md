# Backlog — catalogue edits not yet made

Each entry is **Proposed** (awaiting the maintainer's decision) or **Agreed** (decided, not yet done).
Remove an entry in the change that does it; record the decision in `DECISIONS.md` as usual.

## Proposed

### 134. A question only someone else can answer has a place in the spec
**Proposed** (2026-12-01). `delivery-spec` rule 12 divides decisions between the person and the author.
One that belongs to a third party — the lead, whoever runs the infrastructure — falls to the author, and
rule 13 then keeps what the author decided out of every file, so nothing in a ready spec says which statement
waits for an answer. In one project eight such decisions were written as questions, each with what was
taken meanwhile; the answers changed five, and four specs already `ready` were corrected before they
were implemented. Where a question held several decisions or assumed the author's context, it came
back as not understood.

The change, with no command, template or section: rule 14 gains *"A question only someone else can
answer is worded so the person can send it as it stands: one decision, in terms its reader can answer,
with what the spec takes meanwhile. The spec marks the statement resting on it as awaiting that answer,
which holds it back no more than an unchecked one."*, and rule 13 says its ban on a file does not cover
such a question. Rule 9 names that mark beside the unchecked one. The form — a message, a file, a
request — stays the person's. A changed answer that reaches a frozen section goes through rule 10.

Against: every case predates D222; agents wrote such files from one sentence of instruction; and no
question whose options included asking another person was answered that way. Rule 12 filters first, so
the rule must not become a way to route to others what the person would settle.

**Close unbuilt if** the next specs that meet such a question have it sent and what was taken meanwhile
traced without the rule, or if none meets one. **It worked if** a question reaches its reader unedited,
is not asked twice, and a changed answer finds its statements by the spec's marks alone.

### 136. The isolation reset empties only what a test left
**Proposed** (2026-12-02). `test-principles` reliability rule 2 asks for an empty store at every test and
says nothing of its cost, and `flat-test-integration-setup`'s wipe names every table, after every test. In
one suite of 2932 integration tests over a relational and a column store the reset outweighed the tests:
median 0.12 s against 0.02 s for the body. Emptying only the tables left with rows, asked of the store in
one query, took the local run from 445 s to 254 s, every test passing in file order. The cost was the store
emptied one table a round trip — 72 ms for 21 empty tables, against 15 ms for a relational truncate of 61 —
and a suite with one small relational store gained nothing (404 s to 400 s). Measured with the method in the
lab repository, `studies/2026-12-01-test-suites/`.

The change: rule 2 gains *"What the reset costs does not grow with the schema: it empties what the test left,
and a test that takes no store does not pay for one."*; the flat template's wipe asks which tables hold rows
before it truncates them, and `## Other bindings` says the same of a store emptied table by table.

Against: a truncate of every table restarts every identity and the selective one only those of the tables it
empties, so a test that asserts a generated number comes to depend on order; the template gains a query; a
suite with one small store gains nothing, so lens 1 may keep the rule and refuse the template line.

**Close unbuilt if** a suite with one relational store shows no measurable cost on the runner too, and no
second suite with another store pays it. **It worked if** a generated suite's teardown stays below its
tests' own time as its schema grows.

Seen on the runner (2026-12-02): the same 2738 tests on two processes took 1847 s before and 708 s after, and
701 s once merged; the migration tests, whose time is the migrations themselves, 742 s against 501 s. One run
each. Against, seen once and not traced: a later branch's run failed twice in the column store, a query killed
while pending and one row too many, where the program cancels its own queries asynchronously. A reset that
asks what holds rows does not see a write or a cancellation still in flight from the test before, and a
faster reset leaves it less time to land.

### 137. The suite can run on parallel processes
**Proposed** (2026-12-02). Nothing in the catalogue says a suite must survive being run on several processes;
only `hex-test-integration-setup` mentions workers, in passing. The same machine ran one service's 1775
integration tests in 404 s on one process and 123 s on four, with no change to a test or a fixture; it had
never been tried. Six repositories written without the catalogue run parallel workers.

The change: a `test-principles` reliability rule — no two processes of one run share what either may change:
each starts its own store, or owns a namespace of its own in a shared one, and a name, a port or a path a
test fixes is unique to the process — and one sentence in `python-toolchain` naming the runner's parallel
plugin as a development dependency added once the suite's wall time is worth it.

Against: a small suite is slower under workers, each of which starts its own containers; the toolchain block
must not carry the plugin for everyone (lens 1: a library with no integration tests).

**Close unbuilt if** agents lay fixtures that run in parallel unprompted in the next suites. **It worked if**
a suite laid from the skills passes under four processes the first time it is tried.

### 138. A migration is tested by the chain, not by one test file per revision
**Proposed** (2026-12-02). `persistence` rule 20 asks for one round trip of the whole history.
`hex-test-repository-contract` names `test_<NNNN>_migration.py` in its neighbours and in rule 11, and
specs list each revision's upgrade and downgrade as behaviour, so agents write a file per revision. In one
suite 10% of the integration tests, 296 of 2932, were such tests, matched by file name, and took 49% of the
workers' time; what most assert is the DDL restated, or the down and up the chain already runs.

The change: rule 20 gains *"A revision has a test of its own only where it rewrites or deletes rows, or
refuses to run on some of them, and that test goes once the revision has shipped everywhere, since it is
never edited again."* `hex-test-repository-contract` drops the per-revision file name and points at it.
`delivery-spec` rule 5 says that a schema change's reverse is the chain's to prove, not a path to list.

Against: the count is by name and mixes in the chain's own tests; a test kept until the revision ships needs
someone to delete it; and where a revision is slow to ship, its test still costs the suite.

**Close unbuilt if** a spec written with the present rules lists no per-revision path in the next changes
with a migration. **It worked if** the next migrations add no test that restates DDL.

Seen again (2026-12-02): the same suite had no round trip of the whole history at all, though rule 20 asks for
it, and 214 tests of one revision each. Reworked, it has the round trip and 49 revision tests, those that move
or refuse rows. The time barely moved, 490 s to 426 s: each remaining test migrates to its revision first, at
about 20 s of a worker each, so what a migration test costs is the chain it climbs, not what it asserts. The
rule therefore saves writing and reading, and a suite that wants the minutes back keeps few such tests or
starts them from a prepared schema. The slow tests had also been moved out of the gate into a nightly job that
pointed at a deleted branch, and ran nowhere for six days (see 142).

### 139. A test's subject is the program, whatever the spec lists
**Proposed** (2026-12-02). `test-principles` asks of an assertion whether a plausibly wrong body would fail
it, and of a subject nothing. `delivery-implementer` writes "one per contract and per path the spec lists",
so a spec line that names a removed error code, a manifest's field, a pipeline's readiness count or a setting
that must be absent becomes a permanent test that fails only when someone edits that text. Of 27 such tests
traced in two projects most came from a spec or a plan an agent wrote; of 157 whose writing was found, 145
were written by a spec's build; none was asked for by a review. No sentence of the catalogue orders a test
of CI, a chart or documentation, and none forbids it. Six repositories written without the catalogue carry a
test of their own CI file too, so an agent does this unprompted; the catalogue makes every such line a test.

The change: `test-principles` gains *"A test names the defect of the program it would catch. One whose only
failure is an edit of the text it copies — a configuration file, a statement of the schema, a list of names,
the absence of something removed — is not written, even where a spec lists it: say so instead."* with the
exception that an agreement between two artifacts nothing else compares is a real subject (an image tag
named in two files; a rule of `test-architecture-rule`). `delivery-implementer` step 2 and `delivery-spec`
rule 5 say the same without naming the skill, as the plugin must read alone. `hex-test-domain` rule 11 and
the pyramid's first row, which order a test of every enum value and of the exception catalogue, are read
again under it: a value the store or the wire depends on is an agreement of two artifacts, the rest is not.

Against: some such tests do catch drift, and the exception is where an agent will put every one of them; a
guard a person decided to keep may be what a repository asked for; about 85% of the tests in those projects
are of behaviour, so this removes noise, not run time.

**Close unbuilt if** the next specs built carry no such line. **It worked if** an implementer declines one
with the reason, and the person agrees.

Seen across ten repositories (2026-12-02), about 12 800 tests, each verdict to delete checked by an agent who
tried to name the defect the test would catch: about 950 to delete, 80 to shrink, 65 refuted. The share was
about 5% where no catalogue was used and about 10% in the project built from specs, so agents write such tests
unprompted and the spec pipeline roughly doubles them; one sample. Almost every refutation was a test that
looked like a copy of configuration and was the only guard of a failure that would be silent in production: a
deploy that must not roll back after its migration ran, a secret never overwritten with an empty value, an
alert rule whose metric name is misspelt, a value stored or sent with no second source. So the rule cannot be
"no tests of configuration". The question is what the mistake would do with the test gone: **keep a test
whose mistake would pass silently or do harm in production; drop one whose mistake fails loudly at once, or
that another kept test catches.** By it 23 of 31 alert-rule tests stayed, 11 of 33 deploy-script tests. Where a
copy went and left a gap, the rework compared two sources instead of restating one: settings classes built
from the chart's values, form codes against the published schema's enums, every enum value stored under its
CHECK. New kinds seen beside those above: a test of a dependency's behaviour; a test that keeps dead code alive
(a module only its test imports); a copy of shipped data, one of 4482 lines.

### 140. One behaviour is pinned once, at the cheapest layer that can see it
**Proposed** (2026-12-02). The pyramid says what each layer catches, and no rule says a behaviour caught
below is not asserted again above. The family skills ask for the repetition:
`hex-test-restapi-endpoint` rule 1 wants a test for every error code the route advertises, over HTTP, and
*Datastore contract* rule 4 and the flat rule over it a forced driver error on each kind of call, read by
agents as on each method. In two projects 7 of 8 sampled behaviours were asserted at two or three layers; one
route had 135 HTTP tests; one had about 62, the other about 66, tests of a store failure's translation.
`flat-test-entrypoint` rule 4 already forbids a wrapper test that repeats the body's own and was ignored.

The change, to be worked out with its review: `test-principles` states that a behaviour is asserted at the
lowest layer that sees it, and a higher layer asserts what only it adds. An endpoint then has one test per
distinct mapping of a refusal — a code a shared handler maps is proven once for the app — and a translator
shared by a store's methods is proven once for writes and once for reads, while a constraint's own name and
conflict path stay tested where the translator branches on them.

Against: D134 and D136 set the present rules after review, for defects an untested read or write would hide,
so this needs a case that outweighs them, not a count; a method that skips the shared translator is then
caught by nothing, unless a check of the source can see it; and the saving is in writing and reading tests,
since endpoint tests were 85 s of the 1694 s of worker time measured.

**Close unbuilt if** a review of those tests finds that most of the repeats would each catch a defect the
lower one cannot. **It worked if** a suite built from the same spec is smaller and the defects planted in it
are still caught.

Seen in the rework (2026-12-02): the service whose routes were pinned by lists of paths, fields and counts in
many tests had no snapshot of its published schema; one committed snapshot, compared by equality and
regenerated by a command, replaced them and took its cases from 829 to 652. The other service of the same
team had one already. No skill names it: the published contract pinned whole, once, is how this rule reads
for an HTTP service, and the route's own tests then assert behaviour, not the schema.

### 141. The check that schema and migrations agree states what it cannot see
**Proposed** (2026-12-02). `hex-persistence`'s `REVISION.md` runs `alembic check` because nothing else reports
the tables and the revisions drifting apart, and says nothing of what it skips. It compares neither CHECK
constraints nor a partial index's predicate, which was found in two projects. In one of them about 20 CHECK
constraints were asserted only by their own revision's test, never at head; with those tests deleted nothing
would have seen one dropped. Its rework added one test at head: every CHECK the metadata declares exists with
its definition.

The change: `persistence` rule 20's neighbourhood gains the obligation — the agreement between the declared
schema and the migrated one covers every constraint the code relies on, and what the comparison tool does not
compare is compared by a test at head — and `REVISION.md` names the two kinds Alembic skips under its binding.

Against: a test that reads the store's catalogue is store-specific; with 138 built, the revision tests that
covered these are gone, so the gap is real only once 138 is.

**Close unbuilt if** the tool's next version compares both. **It worked if** a generated service's suite fails
when a CHECK is dropped by a revision.

### 142. A test no check runs is deleted or put where one runs
**Proposed** (2026-12-02). Three cases in one team's repositories: 224 tests of a development stub that the
pipeline never ran; an instructions file stating that the pipeline runs a static check it does not run; and
migration tests moved out of the merge gate into a nightly job that pointed at a deleted branch, so for six
days they ran nowhere while each change still paid for keeping them. Nothing in the catalogue says where a
test must run.

The change: `test-principles` gains *"Every test runs in a check someone sees fail: the gate a change passes,
or a scheduled run whose failure reaches a person. One that runs in neither is deleted or moved into one."*,
and the same of an instructions file that names a check: it names one that runs.

Against: a local-only suite for a tool used by hand can be legitimate; a scheduled run is outside what a skill
can see, so the rule is checkable only by reading the pipeline.

**Close unbuilt if** no second team shows it. **It worked if** a repository that moves tests out of the gate
also shows where they run and who sees them fail.

## Agreed

Every earlier item has landed or was closed (D130–D178, D191, D192, D195–D198, D201–D210, D212–D214,
D216, D217, D219, D220, D222–D230, D232).

### 125. The flat family is renamed `layered`
**Agreed** (maintainer, 2026-11-23). "Flat" names no architecture anywhere outside this catalogue, so a
reader meeting `flat-*` has nothing to look up, while the style it covers has an established name:
the layered architecture (Richards, *Software Architecture Patterns* ch. 1 and *Fundamentals of
Software Architecture* ch. 10), packaged by layer (Brown), with transaction scripts above it (Fowler) —
the last two already cited in `flat-layered`. It pairs with `hex` as one named style with another, and
the literature separates the two on the axis this catalogue does: dependencies run down to the data
access in one and in to the domain in the other. This reverses D1, which kept `flat-*` because no one had
asked; the maintainer now has.

The change: `pyhouse-flat` becomes `pyhouse-layered`, every `flat-*` skill takes the `layered-*` prefix,
and `flat-layered` becomes `layered-architecture`, the mirror of `hex-architecture`. "The flat family"
and "a flat service" become "the layered family" and "a layered service" throughout, including the
argument `/pyhouse:setup` and `/pyhouse-universal:adopt` take (`hex | layered`), the prefix table in
`meta-skill-author` and `CONVENTIONS.md`, both indexes and their counts, the top-level `README.md`,
`CLAUDE.md`, `kickoff.md`, `.claude/commands/commit.md`'s scope vocabulary, `QUESTIONS.md`'s test-service
table, and `tools/skill_prompts.json` and `tools/measure_skill_loading.py`. `DECISIONS.md` and
`CHANGELOG.md` are history and keep the old names. Since `hex-architecture` also speaks of layers,
`architecture-choice` says in one sentence what tells the two apart, so "layered" is not read as "has
layers".

It is a break: a project that names a `flat-*` skill, or whose `CLAUDE.md` section `adopt` wrote lists
them, stops resolving them, so every plugin whose files change takes a minor bump below 1.0.0, and the
release note tells such a project to rerun `/pyhouse:setup` or `/pyhouse-universal:adopt`. It lands
alone: the marketplace keeps its name and its seven plugins.
