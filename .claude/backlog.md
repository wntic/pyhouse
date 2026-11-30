# Backlog — catalogue edits not yet made

Each entry is **Proposed** (awaiting the maintainer's decision) or **Agreed** (decided, not yet done).
Remove an entry in the change that does it; record the decision in `DECISIONS.md` as usual.

## Proposed

Every item proposed up to 121 was decided on 2026-11-18 (D204): 116 closed, 120 folded into 117, the
rest agreed below.

### 123. A fix of a defect already on the mainline asks for a review check
**Proposed.** Tried first in the producer, whose `CLAUDE.md` asks it since 2026-11-22: when a change
fixes a defect that was already on the mainline, the agent asks the person whether
`/pyhouse-delivery:change-review` should have caught it from the diff that brought it in, and on a yes
proposes an entry for `.claude/review-checks.md` (D214) — trigger, check, incident — written only once
they agree; a defect that diff could not show earns none. Nothing else reminds anyone: D214 gives the
file a reader and no writer, and a retrospective was closed unbuilt (D219). Proposal once it has worked on a few fixes there:
the obligation in the catalogue, where an agent fixing a defect already is — beside `test-principles`'
*A defect's test*, which every fix already loads, or in the fix form of `delivery-spec` — and
`/pyhouse-universal:adopt` adds one row to its section pointing at it, so `/pyhouse:setup`, which runs
adopt, sets it up; never in `pyhouse` itself, which states no rule (D205), nor in `pyhouse-git`, which
cannot name the review. Open: which owner, since one is about tests and the other only reaches fixes
made through a spec; and whether the producer's line was followed — counted on its next fixes of
defects that reached `main`.

### 126. The catalogue is split by subject: Python, delivery, and optionally git and releases
**Proposed** (maintainer, 2026-11-27), and narrowed on 2026-11-30: its first step landed as D226, so a
repository in any language installs delivery with the review, git and secrets without Python. What is
left is separate repositories or marketplaces, each part with its own version line and tags (a tag names
one released thing, `python-versioning` rule 13), its own `DECISIONS.md` and `CHANGELOG.md`, and a name
that does not say Python. It also has to settle the four rules `CLAUDE.md` states for git and Python
both, `/pyhouse:setup`'s dependency list, the three commands it runs, and which part `tools/` goes with.
Waits for a second language to have skills of its own. Open: whether git stays separate from delivery.

### 128. `/pyhouse-delivery:spec` has the claims checked by an agent that did not write them
**Proposed.** Step 4 is the author checking their own statements. In the week D222 describes, all four
groups of specs added, unasked, a reviewer that read the spec against the code, and it was the filter
that paid: at least 31 blockers in one group of 29 specs, before any code. Its own fixes broke things
four times, caught by a recheck. 23 of 23 authors of the first group did not run the command at all,
only the skill. Proposal: step 4's check is done by one agent given the spec and the repository, one for
a batch of specs written together, **in place of** the self-check and not after it (D192), with one
recheck of what changed. Open: whether a small fix needs it; what it costs on one ordinary spec —
measure before building.

### 133. `change-reviewer` asks about a failure that is dropped, and about a regenerated snapshot
**Proposed** (2026-11-30, from the review of D226). Two gaps in its lenses, both confirmed by the
verifier, neither seen to have let a defect through. Lens 2 asks what a call raises and whether it is
caught or escapes; a failure that is neither, only dropped, is asked about nowhere: an error value
ignored, a promise nobody awaits, a background task whose result nobody reads. Lens 3 question 4 names
"a test", and the reading steps skim generated and data files, so a stored snapshot or golden file
regenerated to match broken output is never classified as form or meaning, and the stop on a meaning
edit never fires. Proposal: in lens 2 question 1, "can raise, or return as an error" and "or is it
dropped — an error value ignored, a task or promise nobody waits for?"; in lens 3 question 4, "a stored
snapshot or golden file holding the values a test expects is part of that test". Measure first: D214 saw
an added section cost a finding the lenses had made before.

## Agreed

Every earlier item has landed or was closed (D130–D178, D191, D192, D195–D198, D201–D210, D212–D214,
D216, D217, D219, D220, D222–D226).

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
