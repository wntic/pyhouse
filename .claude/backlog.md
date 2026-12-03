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

### 143. A stored enum's constraint accepts every member
**Proposed** (2026-12-04). Nothing binds a test that the constraint storing an enum accepts every member.
`persistence` rule 11 says the constraint over the text column matches the program's enum, and the test at
head that D236 added compares the declared schema with the migrated one, not the enum with the constraint.
So a member added to the enum but not to the CHECK passes every test and fails at the first production write
that uses it. The rework D237 records added exactly this test: every enum value stored under its CHECK.

The change: the datastore contract skills (`hex-test-repository-contract`, `flat-test-persistence`) ask for
one write per member of each stored enum, through the subject, read back.

Against: one more test per stored enum; and it holds only against the migrated schema, since a constraint the
table declaration builds from the enum still differs from the list a revision froze.

**Close unbuilt if** the next services built from the skills write such a test unprompted, or store no enum.
**It worked if** a member added to an enum alone reds the suite of a service built from the skills.

### 144. The published contract is pinned whole, once
**Proposed** (2026-12-04). A service whose routes were pinned by lists of paths, fields and counts across
many tests had no snapshot of its published schema; one committed snapshot, compared by equality and
regenerated by a command, replaced them and took its cases from 829 to 652. The other service of the same
team had one already. No skill names it: the published contract pinned whole, once, is how D238's rule — a
behaviour asserted once, at the cheapest layer that sees it — reads for an HTTP service, and the routes' own
tests then assert behaviour, not the schema. D237 allows the copy: the clients that read the document are
deployed outside the repository.

The change: `hex-test-app-invariants` gains one committed snapshot of the published document, compared by
equality and regenerated by one command, so a change to the contract shows in review as that file's diff.

Against: `hex-test-app-invariants` rule 1 takes every input from the app, "never from a value frozen into
the test", so that adding an endpoint costs nothing in that directory; a snapshot is regenerated on every
route change, which revisits that rule. Seen in one team's two services.

**Close unbuilt if** the next services built from the skills pin no part of their published document in
route tests, so a snapshot has nothing to replace. **It worked if** a change to a route's published shape
shows as one file's diff, and no route test asserts a path, a field list or a count of the document.

## Agreed

Every earlier item has landed or was closed (D130–D178, D191, D192, D195–D198, D201–D210, D212–D214,
D216, D217, D219, D220, D222–D230, D232, D235–D238).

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
