# Backlog — catalogue edits not yet made

Each entry is **Proposed** (awaiting the maintainer's decision) or **Agreed** (decided, not yet done).
Remove an entry in the change that does it; record the decision in `DECISIONS.md` as usual.

## Proposed

### 145. Research what "loop engineering" would add to delivery's loop
**Proposed** (2026-12-05, research before any edit; the evidence of one run added the same day). "Loop
engineering" is a recent name for designing the loop that runs an agent again and again toward a goal with
little human involvement. As its sources describe it, such a loop is started on a schedule or an event, stops
on a condition a machine checks, keeps its state between runs, has its result verified by something other
than the agent that produced it, and caps its cost. Sources to start from, none yet read in full: IBM's
overview (ibm.com/think/topics/loop-engineering), the paper "Loop Engineering: Building Blocks, Adoption,
and Impact" (arXiv 2608.21884), and DeepLearning.AI's course on it. The term is young and its definitions
differ between authors, so check each claim against the source before using it.

`pyhouse-delivery` already runs a bounded loop. The implementer runs the gate itself, a reviewer that wrote
none of the code reads the diff, and one round of fixes is rechecked once before the person decides. D192
set that cap because a review loop without one does not converge.

One run on record built a loop around it. In one team's rewrite of a system of several repositories, an
orchestrating session wrote no code. It worked a queue of 53 ready specs in three lanes, ran each through
`/pyhouse-delivery:implement`, and kept its state in the queue file, a log and commits. It was given in
advance a check of each spec's readiness and dependencies, the team's caps (three full gate runs a step, one
review, one fix round, one recheck), a list of stops and a list of what it must never do. It landed the 53
specs in 30.5 hours, with monitors on CI and scheduled jobs that reported progress. Against the five
properties:
- it was started by hand, once, not by a schedule or an event;
- each spec stopped on the gate and one recheck, the whole run on an empty queue;
- part of its rules lived only in its context, which grew to about 970 thousand tokens across two
  compactions; following the mainline's CI was not a step of the queue, and a red pipeline went unnoticed
  for about four hours;
- the review caught 22 important findings and the recheck three incomplete fixes, but live checks were
  turned off for speed and nothing ran the system end to end before the major release tag; the two
  end-to-end runs that followed found 13 problems, 12 of them defects, and no gate or review had caught
  any of them whole before its merge;
- the person sent 71 messages in those 30.5 hours, and the loop ran alone only for one night of about eight
  hours. The messages were status questions, permissions and access, knowledge only the person had, and
  product answers. The lab's study of that week judged the first three removable by a file written before
  the start.

Most of what that run lacked is orchestration rather than delivery: a check of the whole system every few
specs, consents and knowledge filed before the start, and a step that follows each push's pipeline to its
end. The orchestration lives in the project's own repository, which the catalogue left outside itself on
2026-11-16 until a condition in the lab's discussion of that date is met. D192 also dropped running several
implementations at once, to return only if one at a time proves too slow, and this run's three lanes are
evidence on that condition.

The research: read the sources and record them in `.lab/external` with their README row, whatever the
verdict. Compare each of the five properties with delivery and with that run, and say for each finding
whether it belongs to delivery, to orchestration outside the catalogue, or to neither. Name a property for
delivery only if delivery lacks it and a session on record shows what its absence cost. Say whether the run
meets either condition above.

Against: D192 removed steps that served a longer loop. After reading the study of that week, the maintainer
judged that the bottleneck was questions to the person, not the loop. The run is one project's, with no
control run. The term may be a buzzword for practice this catalogue already has.

**Close unbuilt if** the reading names no property that delivery lacks and whose absence cost a recorded
session something. **It worked if** a change it leads to shortens a session or catches a defect the
current loop let through, counted by `/retro`.

### 146. A reviewer searches only what git tracks, and never prints a file of secrets
**Proposed** (2026-12-08, from one session's transcript). On 2026-12-03 a `change-reviewer` in find mode,
run by `/pyhouse-delivery:implement`, wanted to know how a new key reached the test environment. It ran
`grep -rn <KEY_NAME> <the environment's directory>` in a repository next to the one under review. The
directory held a git-ignored file of `KEY=VALUE` lines, which that repository's README says an agent never
reads. The grep printed the key's line with its value into the session's transcript, and the person was
asked to revoke and replace the key. The orchestrating session forbade the search in its prompts to the
agents that came after, so the rule existed only in that session's context.

Two guards missed it:
- `pyhouse-secrets` knows a file of secrets by a dotenv-like name (D208). The file was named `keys`, so the
  hook had nothing to refuse.
- `spec-reviewer` says "never print a file of secrets" (`agents/spec-reviewer.md`); `change-reviewer` has no
  such line. The line alone would not have stopped this case: the agent did not know the grep would reach
  the file.

The proposal is in `change-reviewer`, and in `spec-reviewer` for the same reason. Search with `git grep`,
which skips untracked and ignored files, where a file of secrets lives. Use `grep -r`, `rg` or the Grep tool
on a directory only where `git grep` cannot reach the files: then name the files, never the directory. Keep
"never print a file of secrets" in both. `delivery-implementer` needs no line: it edits such a file without
reading it (D209), and its searches serve its own change.

Against: one incident, in one project. `git grep` misses a generated or untracked file the change relies on,
and the reviewer then has to name that file. Widening the hook to any file under a directory named
`secrets` was considered instead. It would replace D208's name rule with guesses about layout, and it would
still miss `keys` stored anywhere else.

**Close unbuilt if** the maintainer judges one leak in a neighbouring repository not worth a rule. **It
worked if** no reviewer's search reaches an ignored file in the transcripts `/retro` reads after the change.

## Agreed

Every earlier item has landed or was closed (D130–D178, D191, D192, D195–D198, D201–D210, D212–D214,
D216, D217, D219, D220, D222–D230, D232, D235–D241, D244, D245).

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
