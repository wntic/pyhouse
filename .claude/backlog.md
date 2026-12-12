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

### 147. Will three digits be enough for a spec number?
**Proposed** (2026-12-12, a question before any edit). The catalogue sets no width for a spec number.
`/pyhouse-delivery:spec` reads the specs a repository already has for their numbering, so the width is the
project's convention. The meta-repository the team works from writes it as `NNN-<change>.md`. One project
has reached spec 162 since 2026-10-19, about twenty a week (*check both figures before using them*), and at
that rate it reaches 999 within a year. Past 999, the files no longer sort by name in number order, and
nothing says yet whether the old files are renamed when the width grows.

To answer: whether a project should simply move to a fourth digit when it needs one, what that does to a
repository that already has specs (renames, links to them from other specs and decision records, branch and
commit text that cite a number), and whether any of that is the catalogue's to say. If it is, at most one
sentence in `/pyhouse-delivery:spec` or `delivery-spec`, such as "a number is never reused, and widening the
number renames nothing". Otherwise it belongs to the meta-repository's convention.

**Close unbuilt if** the answer is the project's convention and the catalogue needs no line.

### 148. Agents write long comments in every kind of file, not only in Python
**Proposed** (2026-12-12, by the maintainer). Agents write a block of explanation for the smallest change.
In one team's infrastructure repository, a one-line SQL `GRANT SELECT` carries three lines of explanation,
and across its infrastructure files every working line has three or four lines of comment. In the team's
Python projects the maintainer has stopped this with an architecture test that fails on a comment of more
than one line (*check where that test lives and what exactly it matches*).

What exists: `python-style` *Comments* already holds every hand-written file a project writes to one short
line of why: source, migrations, `pyproject.toml`, the `Dockerfile`, CI and scripts. But it ships in
`pyhouse-universal` and fires on Python work. In a repository with no Python, such as SQL migrations,
infrastructure, CI or Helm, nothing loads it. "Everywhere" also covers the prose agents write: specs,
commit bodies and decision records.

To answer: which of these places the existing rule fails to reach, and why: whether the skill was not
loaded, or was loaded and not followed. Is a check (the architecture test, or a hook) what actually works,
and if so, is it the catalogue's (`test-architecture-rule`, or a plugin outside the Python graph such as
`pyhouse-git` or `pyhouse-delivery`) or the project's own? Under the catalogue's rule that a defect becomes a
rule, the evidence needed is a run that shows the skill loaded and the comment written anyway.

**Close unbuilt if** the rule is already where the agent reads it and only a project-side check is missing.

### 149. Rework the test skills from the test audits and the testing books
**Proposed** (2026-12-12, by the maintainer). The maintainer regularly reviews the unit and integration tests
agents write with the catalogue and deletes what is not needed, and the results are in the lab's study of
test suites (2026-12-01) and its follow-ups. D235–D240 came out of the first pass. Two problems are left.
The maintainer cannot judge by hand which tests are right, and there are too many to read. And the suites
the agents write are heavy: they load the CI runners and the test machines.

The work: take the audits' findings, read the testing books in the engineering wiki (searched through
`qmd`, read-only) beside `test-principles` and the family test skills, and propose what changes. Cost is the
measure: how long a suite runs and how much load it puts on a runner, as well as what it catches. A book's
point reaches a skill only past D207's filters, the last of them an agent seen to get it wrong without it.

**It worked if** a project's suite, generated again or pruned by the new rules, runs in less time on the
runner and catches what the old one caught.

### 150. Does `meta-skill-author` keep a skill written outside the catalogue general?
**Proposed** (2026-12-12, by the maintainer). Two skills written recently were poor: the draft
`pyhouse-ops` skills (held, D246) and a team devops engineer's CI skill that the maintainer rewrote almost
completely. They did not always state the obligation, and they bound to specific tools and to one
project's setup. Both are skills for one team's repository, not catalogue skills.

To answer first: was `meta-skill-author` loaded while they were written, and do their defects break a rule it
already states (obligation before mechanism, one binding under a named heading, the placeholder vocabulary)
or one it lacks? Then: does a team's own skill need a shorter version of the same contract, which
`meta-skill-author` could state or a separate skill could hold, outside `pyhouse-universal` if that is where
it fits?

**Close unbuilt if** each defect breaks a rule `meta-skill-author` already states and the skill was
simply not loaded or not followed.

### 151. Review the catalogue's skills against the engineering wiki
**Proposed** (2026-12-12, by the maintainer). The maintainer's engineering wiki (books on architecture, data
and testing, still growing, read-only, searched through `qmd`) is now available. Read it beside each skill,
owner first, for an obligation a book states and the skill lacks, or for a rule a book contradicts. D207
governs what may come in: a book is a lens on the owning skill and never ships, and a point passes its five
filters only when an agent without it is seen to get it wrong. Test skills are 149's. The rest can go a
family at a time, the universal skills first. Every point considered gets a line in the lab, taken or
not.

**It worked if** a change it leads to catches something in generated code that the catalogue let
through before.

### 152. Research how teams now build software with autonomous agents
**Proposed** (2026-12-12, research before any edit; widens 145, which becomes one of its parts). The team
starts every task in a meta-repository, whatever its size: discussion, design, specs, implementation,
across one service or several. The maintainer wants to go further, towards an approach that runs on its
own and interrupts them only for serious questions, so they can do other work. The sources to look for
are the newest practices in agent-driven development. Names heard so far: "software factories", and Linear,
an issue tracker the team lead mentioned, for its ideas on agents. Find out what each one actually is.

Earlier decisions do not settle the question. A plugin for the meta-repository was put off on 2026-11-29,
not refused, until a second meta-repository exists (the lab's study and discussion of that date). The
maintainer has since said that the result need not live in pyhouse. A separate marketplace, or the
meta-repository itself, is acceptable where that is where it helps. That reopens the question of
describing the meta-repository approach in writing.

The research: record every source in `.lab/external` with its README row. For each practice say what it
does, whether the team's approach already has it, and where it would go: delivery, the meta-repository, a
separate plugin or nowhere. The evidence is the sessions on record, the 53-spec run in 145 first. The
measure is fewer and later interruptions to the person: messages per landed spec, hours run alone, defects
found after the merge.

**Close unbuilt if** nothing found is missing from the current approach at a cost a session shows.

### 153. Should the catalogue stay MIT if it grows into something larger?
**Proposed** (2026-12-12, a question for the maintainer, researched first). If the work in 152 or 154 grows
into something substantial, is MIT still the right licence? To research: what MIT permits a third party
(taking it into a commercial product without giving anything back), what the usual alternatives change
(Apache-2.0's patent grant, a copyleft licence, a source-available licence), what a change does to versions
already released under MIT, and the open upstream question D3 left about `coupling`'s source. The decision
is the maintainer's. The research only sets out what each choice changes.

### 154. An approach for designing applications and systems, backed by the wiki
**Proposed** (2026-12-12, by the maintainer). The maintainer wants an agreed approach to designing an
application or a system before its specs: agents or skills that work through a design with the person,
and that can query the engineering wiki once it is complete so architectural choices rest on the books
rather than on the model's defaults. An earlier idea of architecture agents or skills was turned down in
pyhouse (*find that record and its reasons first: a quick search of `DECISIONS.md` and `.lab/external`
found none*). The maintainer has since allowed the result to live outside pyhouse: a separate marketplace or
plugin, as long as it is useful.

To answer: what such an approach produces (a design record, contracts, a diagram, see 155) and where it
sits relative to `/pyhouse-delivery:spec` and `architecture-choice`. How would an agent on a team member's
machine reach the wiki, given that `qmd` runs on this one? And which design sessions on record would it have
changed?

### 155. Which diagrams help a reader, and where do they render?
**Proposed** (2026-12-12, research before any edit). What an agent explains is often hard to follow, and a
diagram could help, both in explanations and to show architectural components. To research: which kinds of
diagram serve which purpose (structure, sequence, state, data flow, deployment); which notations render
without extra work wherever the team reads (a terminal, VS Code, GitHub and GitLab, a published page);
and how readable each stays at the size an agent draws it. The outcome may be a rule on when an agent
draws one and in which notation, owned by delivery (a spec, a review) or by the design approach in 154.

### 156. Can an agent learn to estimate how long a task takes?
**Proposed** (2026-12-12, an experiment the maintainer expects may fail). Asked for an estimate, an agent
says two days and finishes in an hour. The idea is to read this machine's Claude Code transcripts for the
last two months and pair each task's size and kind with the time it actually took, to see whether
anything predicts the duration well enough to teach an agent. `tools/usage_stats.py` already counts sessions
without a model. Reading them with agents spends the usage window, so each batch is the maintainer's call
(D211).

**Close unbuilt if** nothing in the transcripts predicts duration better than the agents' own estimates.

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

**Close unbuilt if** the frontend defects on record are ones the language-free plugins and a project's
own instructions already catch.

### 158. Research how a service's documentation is organised so it stays true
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
separate plugin (see 152, 154).

**Close unbuilt if** the staleness on record is already forbidden by a rule the team has and was not
followed, rather than allowed by a missing one.

## Agreed

Every earlier item has landed or was closed (D130–D178, D191, D192, D195–D198, D201–D210, D212–D214,
D216, D217, D219, D220, D222–D230, D232, D235–D241, D244, D245,
D247, D248).
