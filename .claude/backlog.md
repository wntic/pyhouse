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

### 135. A review asks what shows that an added rule is needed
**Proposed** (2026-12-01). A rule an agent already follows is a line every reader pays for with no output
changed: D216 closed one on that ground, and D207's filter 5 asks it of a fragment taken from a book.
Neither `QUESTIONS.md` nor `meta-skill-author` asks it, so `/review-skills` does not, and a rule written
ahead of any failure passes: `python-process-stop` (D155) was withdrawn before release by D156 because it
answered no defect seen in a generated service.

The change: lens 3 of `QUESTIONS.md` gains *"For a rule the change adds: which seen defect, or which run
of an agent without it, shows it is needed? With neither, adding it is a finding."* It is asked of a rule
the change adds, or widens, and never of one already there: a rule an agent follows unprompted may still
be what a review holds code to, and asked of every rule it would propose undoing recorded decisions. The
verifier checks the defect or the run named, not whether a model would follow the rule: that is settled
by running it, and a run is the maintainer's call (D211).

Against: a rule may be worth stating as a review criterion alone, with no defect seen, and the maintainer
can already refuse it; and a reviewer who cannot run anything may take a named defect on trust.

**Close unbuilt if** the next changes that add a rule each name what shows it is needed without being
asked. **It worked if** a review drops or returns an added rule for want of a defect or a run, and the
maintainer agrees.

## Agreed

Every earlier item has landed or was closed (D130–D178, D191, D192, D195–D198, D201–D210, D212–D214,
D216, D217, D219, D220, D222–D230).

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
