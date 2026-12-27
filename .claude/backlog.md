# Backlog — catalogue edits not yet made

Each entry is **Proposed** (awaiting the maintainer's decision) or **Agreed** (decided, not yet done).
Remove an entry in the change that does it; record the decision in `DECISIONS.md` as usual.

## Proposed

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

### 167. Do agents use the engineering wiki now?
**Proposed** (2026-12-25, by the maintainer). **Not before 2027-01-08**: the check needs two weeks of sessions. Until
2026-12-25 agents saw the instruction to consult the maintainer's engineering wiki before a design decision and
rarely did: of seven decision records written in the team's meta-repository since 2026-12-16, two had a search of
their own, and no subagent searched. On 2026-12-25 a personal instructions file there tied the search to the steps
that write a decision record or a spec, and asked for a line in the reply saying what the wiki gave.

To count, from the transcripts of 2026-12-25 on: the decision records and specs written, how many had a search
before the decision was settled, whether the pages found were opened or only listed, whether subagents searched,
and how many times a page changed the decision or its reasons. The last is the one that matters; a search made only
to fill the line in the reply is a miss. A reminder hook was refused and is not proposed again.

**It worked if** most of the period's decision records had a search first, and at least one decision or its reasons
changed because of a page.

**If not**, say which failed: the search was not made, it found nothing useful, or what it found changed nothing.
Each has a different remedy, and the last may mean the instruction is not worth its place.

### 168. What fills a session's context, and whether a code graph tool would help
**Proposed** (2026-12-25, by the maintainer). The maintainer wants one task per session and at most one
auto-compaction in it. In the team's meta-repository a session is often half full within minutes: "read this epic
and look at that" is enough, a design discussion is held wholly in the main session, and work that could go to
subagents is done there too. The maintainer supposes that agents read the whole code base each time, and asks
whether a tool that indexes code as a graph of symbols and their uses, queried instead of reading files, solves it.

A first count, over 38 main sessions of that repository in the 14 days to 2026-12-25, says code is not the main
cause. The median session starts at about 65 thousand tokens before any work, is at 109 thousand by its 11th model
call and 159 thousand by its 21st. Of the characters that shell commands and file reads returned, about 46% came
from commands naming documents only, 16% documents and code together, 14% code only, 9% git and the git host, 14%
the rest. The sorting is by the command's text, so it is rough.

In this order, each step measured against that count before the next:
1. **The start.** What the 65 thousand tokens are — instructions, skill descriptions, connected tools' schemas,
   memory — and which of them these sessions never use.
2. **The documents.** Which are read whole and how large they are; whether an epic's entry file can be enough to
   begin from, with the rest opened by section.
3. **Delegation.** Why the main session reads by itself although the maintainer's standing rule is to hand reading
   to subagents: whether the rule is loaded there at all, and whether the workflows name the steps to hand over.
   A design discussion stays in the main session; the reading it rests on need not.
4. **A code graph tool, as a trial.** Compare the candidates, a language server among them, on what they cost the
   context themselves, Python and TypeScript, several repositories at once, and how the index stays fresh. Then the
   same few questions about the code, with the tool and without it: tokens spent and whether the answer was right.
   The runs spend the usage window, so the batch is the maintainer's call. What is found about each tool goes to
   `.lab/external`, taken or refused.

**Studied 2026-12-25**, over 51 main sessions; decided by the maintainer 2026-12-27.
- **The start** is about 79 thousand tokens: 24 the skill listing, 16 memory, 12 the built-in tools' schemas. It grew
  by 13 when memory moved to the account. 61 of the 106 listed skills were used by no session. On
  2026-12-27 local settings there hid the bundled and account-synced skills and one tool; about 12 should go.
- **The growth** is not code: 5–8% of a typical session's, against 27–28% for documents. The supposition does not hold for
  main sessions. An epic's entry file alone was enough in none of five sessions read closely.
- **Delegation.** The rule to use subagents was never loaded there; an older one asking for as few agents as possible
  was. Handing over reading done only for its conclusion would cut the growth by about 30%, at a higher total cost.
  The older rule goes, its reason (a tighter usage limit) being gone; that repository's memory is audited in a session
  of its own.
- **Compactions.** 22 of 41 came from an hour's idleness, not a full context. Of the nine sessions with two or more, five
  held several tasks and four one epic with separable stages. An epic is to be worked one stage to a session;
  the rule is proposed to that repository.
- **A code graph tool**: refused without a trial (step 4 closed), since code is a small part of the growth.
- **For this catalogue:** `change-reviewer` listed `Skill` among its tools and so paid about 24 thousand tokens a run for
  the listing; one run in 50 loaded a skill. Of 40 findings in those runs, three named a skill and none quoted a
  rule. `Skill` is taken out (D268).

**Left:** from 2027-01-10, the same count again over the sessions since 2026-12-27.

**It worked if** the median session of the same kind of work starts lower and reaches its 21st call with clearly
less in context, and sessions with more than one compaction become rare.

### 169. The store's request limit, where a read binds a list
**Proposed** (2026-12-27, by the maintainer, from the retro of 2026-12-13 – 12-26). `persistence` rule 21 and
`test-principles`, *Datastore contract* rule 7, ask that a statement stay within the store's per-statement limit "where
a write takes a batch", and say nothing of a read. In that period three repositories, on two kinds of store, had a
read that bound a list without regard to the limit. One failed in production. One was found on a full export: its list
was capped at a page, but the values were long and the limit was on the statement's bytes. The third was caught by the
change review: the write beside it was chunked to respect the limit, and the read of the same ids was not.

The smallest change: a clause in each rule. Any statement that binds a list, a read's included, stays within the
store's limit, which may be a count or a size in bytes; the test crosses it by the measure the store uses, so with
long values where that is bytes. Against it: the remedy differs by store — chunks in one, a temporary or external
table in another — so only the obligation is general, and a list whose length and values are both bounded far below
the limit needs neither chunks nor a test, which the clause has to say.

**It worked if** the next reads agents write over a caller's list are chunked, or bounded with the bound named.

**Close unbuilt if** the rule cannot be worded without asking for chunks where a list is plainly small.

### 170. The first test of a process does not start on empty tables where a revision seeds rows
**Proposed** (2026-12-27, by the maintainer, from the same retro). `flat-test-integration-setup` rule 6 wipes the
schema after each test and says that "the next test still starts empty". Where a migration seeds rows, that is false
for the first test of each process: it sees the seeds, and every later one does not, so a test passes or fails by its
place in the order. In one service this cause took three separate fixes in the period, two of them to neighbouring
tests in one file, days apart. Its fixture is older than the catalogue, so the template did not cause them; it has the
same gap.

The smallest change: correct the sentence in rule 6, and say there what the template's text already says of such rows —
the test arranges those it needs, or the table is spared by name. The larger one: the session fixture runs the same
wipe once after migrating. Against the larger: a project whose tests rely on seeded rows must then spare those tables,
and the service that had the failures looked at its fixture and left it as it was. The hexagonal setup isolates by
rollback and is not touched.

**It worked if** no further test is fixed for having run first.

**Close unbuilt if** the correction only repeats what the template's text says and no test is written wrong for want
of it.

## Agreed

Every earlier item has landed or was closed (D130–D178, D191, D192, D195–D198, D201–D210, D212–D214,
D216, D217, D219, D220, D222–D230, D232, D235–D241, D244, D245,
D247, D248, D249, D250, D251, D252, D253, D254, D255, D256, D259, D260, D262, D263,
D264, D265, D266, D267, D270).
