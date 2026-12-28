---
name: delivery-spec
description: Use when writing, splitting or checking the spec for one change before it is implemented — a feature or a fix, what it names as contracts, and the behaviour its tests are written from. Owns the spec's sections and which of them exist only where the project has them, the shorter form a fix takes, contracts limited to what other code depends on, the sign that one spec is several, behaviour stated as what each path leaves behind, an optional note in words on how to see a change that shows only in a running process, a step the person must take written as the command they run, the spec's claims about today's system, and about another system it relies on, checked before any code is written, a feature's spec read before it is ready by a reader who did not write it, what is asked of the person and what the author decides and lists as an assumption, and which sections are frozen once the spec is ready — the goal, the scope and the contracts, a fix's symptom — and which may be refined during the work, and the status it carries from draft to implemented, set by the change itself so the mainline reads implemented only once it has landed. Not why a design was chosen — that is the project's own decision record, which a spec points at. - Also when asked for a definition of done, what a spec should say about tests, how large a spec may be, whether a spec should name internal functions and types, how to write up a bug before fixing it, or whether an implementer may change what a spec says.
user-invocable: false
---

# Delivery — Spec

A spec says what one change delivers and what must be true once it is done: what the change adds,
what other code will rely on, and the behaviour its tests are written from. It is written before the
code, with the person who wants the change, and it is short enough to review in one sitting. It is not
a second copy of the code, and it does not carry the reasons for a design.

## When to use vs. neighbours

- Why a design was chosen, and what was rejected → the project's decision record; a spec points at
  the section it implements and restates none of it.
- How the tests written from a spec are written — layers, substitution, assert strength → the project's
  own test rules; in a Python project `test-principles`, in the `pyhouse-universal` plugin, where
  installed.
- The commit or merge message of the change → `git-commit-message`, in the `pyhouse-git` plugin, where
  installed.
- What implementing a ready spec may change besides its own code, and how an edit to what is frozen is
  caught → `delivery-change-contract`.
- What a change breaks, read from its diff once it exists → `/pyhouse-delivery:change-review`, not a
  spec.

## Template(s)

A spec is one Markdown file per change, in the directory the project keeps them in. Section headings
may be in the project's language, worded as the project's earlier specs word them; which sections
exist, and their order, are what the template fixes — never an earlier spec's.
A section the template marks as conditional is left out entirely where its condition does not hold —
never kept with "none" under it.

### A feature

```markdown
# <the key the project's specs use>. <What the change delivers, in one line>

Status: draft

## Goal

<One paragraph: what exists once this change is done that does not exist now.>

## Source

<Only where the project keeps decision records: the record and section this spec implements.>

## In scope / out of scope

- In: <…>
- Out: <… — and the spec that takes it, where one does>
- Code: <the packages or layers this change adds or touches — never its files or the classes in them>

## Depends on

<Only where another spec must be done first: that spec.>

## Contracts

<Only where the change adds or changes something other code depends on — a table or schema, a
message or payload, a function another component calls, an HTTP or command-line surface, a setting's
or metric's name — each with its exact name and shape.>

## Behaviour and failures

<What the change does on its main path, and what invalid input, a repeat or a dependency that fails or
answers late leaves behind, and, where the change holds state, a restart or a partial write — those
the change has.>

## Settings and metrics

<Only where the change adds or changes one: its name, its meaning, and whether it is required.>

## How to see it working

<Only where the change shows only in a running process: what to do to it and what shows it working,
in words.>

## Steps for the person

<Only where the change needs a step an agent may not take: each as the command or script the person
runs, and whether it comes before the change lands or after it.>
```

### A fix

```markdown
# <the key the project's specs use>. Fix: <the symptom, in one line>

Status: draft

## Symptom

<What was observed, where, and how to reproduce it.>

## Cause

<The code that produces it, and why — and how that was established.>

## Regression test

<The test that fails on today's code with the symptom itself and passes with the fix; where no test
inside the suite can reach the defect, the check that would have caught it.>

## Steps for the person

<Only where the fix needs a step an agent may not take: each as the command or script the person
runs, and whether it comes before the fix lands or after it.>
```

## Rules

### What a spec holds

1. **One spec is one change a person can review in one sitting.** It is measured by a sign, not a
   line count: where the work has to be cut into parts implemented one after another, each part is its
   own spec, ordered by **Depends on**.
2. **A fix takes the short form; anything else takes the full one.** A fix states the symptom, its
   cause and its regression test. The test is seen to fail on the code being fixed, on the defect's
   own symptom and not on a failure to build, load or set up, and the fix turns that same test
   green; a test never seen failing proves nothing about the defect. A defect of resources — memory,
   time, work that grows with the data — is shown on the smallest input that still shows it, on data
   the test builds. Where no test inside the suite can reach the defect — it shows only against a
   real external system, or in what no test asserts on, such as a log line — the spec and the fix's
   commit message say so and name the check that would have caught it, never a comment in the code
   or a skipped test. A change that adds behaviour,
   a surface or a schema is a feature, however small, and takes every section whose condition holds.
3. **A spec states what, never why.** Where the project keeps decision records, the reasons live there
   and the spec names the section it implements. Where a spec and a decision disagree, the decision
   wins and the spec is corrected — a draft as rules 8 and 15 say, a ready one by the person, not by
   whoever is implementing it.
4. **Contracts hold only what other code depends on** — a table or schema, a message or payload, a
   function another component calls, an HTTP or command-line surface, a setting's or metric's name —
   with exact names and shapes. A name used inside one component is left out: the implementation lays
   it down, and a spec that fixes internal names and types becomes a second copy of the code that
   drifts from it with every change. The test for each entry: would anything outside the component
   that implements it — other code, a stored row, a dashboard, an operator's command — break if its
   name or shape changed? If not, it is internal. So is a function placed in a shared package that only
   this change calls, and so is the order of steps inside the component's work: **Behaviour and
   failures** says what those steps leave behind, not how they run. An earlier spec that names
   internals is no precedent.
5. **Behaviour and failures is the list the tests are written from.** It names the main path and the
   paths the tests must cover — what invalid input, a repeat or a failing dependency leaves behind,
   and, where the change holds state, a restart or a partial write — so they are decided before the
   code and not discovered in it. Each entry is a result a test can assert: "errors are handled" is
   not one, "a payload with no `id` is rejected and nothing is stored" is. An entry is there for a
   mistake of the program that would pass silently or do harm in production. One whose mistake fails
   loudly before the change ships — the type check, the build or another test the suite already runs
   reds on it; a crash once deployed is not loud — is not listed, and neither is a line whose only
   failure would be an edit of the text it restates: a configuration, a statement of the schema, a list
   of names, the absence of something removed. Where such a text is the only guard of a silent
   mistake, the entry names the two things that must agree, or, where one lies outside the repository
   — rows already stored, clients already deployed, senders already running — the value they hold. Nor
   is an entry what the program does not read or another owner holds — a deployment's values, a
   pipeline's file, alert rules — unless the change is to that file and it has a check of its
   own, which is then the entry. The level each test takes is not the spec's to say. Where the
   project runs its migration chain whole, up, down to the base and up again, a schema change's
   reverse is that run's to prove and not a path to list; where its migrations have a reverse but it
   runs no such round trip, that run is the entry, once, not a reverse per migration. What a
   migration leaves behind is an entry only where it rewrites or deletes rows already stored, or
   refuses to run on some of them.
6. **How to see it working is a hint, not a check.** It exists only where the change shows only in a
   running process — a request answered, a message consumed, a log line written — and says in words
   what to do to the process and what shows the change working. It names no command and no environment
   to start: whoever checks the change works those out from the project.
7. **A step the person must take is written as theirs, as the command they run.** A step goes into
   **Steps for the person** where it needs what an agent does not hold — a secret's value, an account —
   or deletes from an environment the person has not said is the agent's to change, or changes or
   removes a line already in a file of secrets. Where the step puts a secret's value into a file of
   secrets, the command is a script the agent writes: it asks the person for each value as it runs and
   holds none in its text, adds only what is missing, prints the names it touched and never their
   values, and can be run twice; what it prints is what shows the step done. An edit to a file of
   secrets that is none of these — a key added whose value the spec or the project gives — is not the
   person's step but the change's, made without reading the file (`delivery-change-contract` rule 9).

### Checked before code, frozen after

8. **What the spec says about today's system is checked while it is written, before any code
   exists.** A fix's cause is reproduced, or read in the code that produces it; where neither is
   possible, the spec says why. A feature's statements about what already exists — the code it
   extends or calls, the schema and the data it assumes, the decision records it implements — are
   set against the code, the data and the records themselves. A statement the change relies on about
   how a system the project uses but does not own behaves is set against that system's source, the
   documentation of the version in use, or a measurement; where none of these is possible, or the
   person did not agree to the one that is, the spec marks the statement unchecked, in the sentence
   that makes it. A statement that fails its check is corrected, with the person where it is theirs, a
   record's or one they have been shown, then checked again.
   A check reads, a file of secrets only by one that prints no value; one that writes to an
   environment, costs money or calls a real external system runs only once the person agrees, told
   what it touches, and without that agreement it is not run, and is reported as not run. Whether an
   environment is anyone else's is theirs to say.
9. **A spec is ready only once its statements have passed their check, what a feature's reader found
   is answered (rule 15), and the person, shown each finding and its answer, has accepted it as it
   then stands.** A statement marked unchecked under rule 8 does not hold it back: the person accepts
   it as marked. Its status says so, and until then it is a draft that no implementation starts from.
10. **A ready spec's goal, scope and contracts change only with the person's consent.** **Goal**,
    **In scope / out of scope** and **Contracts** are frozen, and so is a fix's **Symptom**: whoever
    implements the spec stops and asks before changing what the change does, what it leaves alone or
    what other code relies on, and never rewrites them to match what was built. The scope's **Code**
    line says where the work is expected, not a limit: code elsewhere is free
    (`delivery-change-contract` rule 1) unless it changes a contract. A cause that turns out
    wrong goes back to the person too, since the fix it implies is a different one. A change the person
    agrees to is recorded in the spec, with its reason. **Behaviour and failures** and **How to see it
    working** may be refined during the work, the edit visible in the diff — a refinement that drops a
    path or changes what **Goal** promises is a change of scope, and asks first.
11. **A spec is implemented once its change is, and the change says so; its key names one spec on
    the mainline.** Its status moves from `draft` to `ready` to `implemented`, and `implemented` is set
    in a commit of the change that implements it.
    The mainline then reads `implemented` only for a change that has landed: a spec still `ready` there
    has not, whether or not work on it began. An implemented spec is not implemented again; a further
    change to what it delivered is a spec of its own. Where the project keeps an index of its specs, a
    new spec gets its row when it is written, and the row changes with the status, in the same change;
    where it keeps none, none is made — the status lines are the index. Where keys are taken in
    sequence, a spec written on a branch takes the next one free there, which another branch may take
    too; a key the mainline holds for another spec by the time the change lands is changed in the
    change that lands later, with every reference to it that change makes. A duplicate already on the
    mainline is no precedent.

### Asked of the person, or decided by the author

12. **The person is asked only what they alone can decide.** A question is asked where neither the
    code nor the records answer it, and another answer would change what the system does for its
    users, a contract, money or data, or could not be undone cheaply. Even then it is not asked
    where only one answer is reasonable. Anything else the author decides. This governs what the
    spec says; a consent another rule requires is still asked.
13. **What the author decided without asking is listed as assumptions when the draft is shown**,
    each with its reason, for the person to overturn. The list goes in the message that shows the
    draft, or that hands it over, and never into the spec or another file: the spec already states
    what was decided.
14. **Questions that do not depend on each other's answers are asked in one message.** Each gives its
    situation, its options and the one recommended, in terms a person who has not read the contracts
    can answer.

### Read by another before it is ready

15. **A feature's spec is read, before it is ready, by a reader who did not write it.** They answer
    two questions: what it contradicts — itself, a decision record, another spec, the repository's own
    instructions — and what goes wrong if it is implemented exactly as written. Where each looks, and
    what counts as a finding, is the `spec-reviewer` agent's; the reader is told where the spec, the
    records and the other specs are, and nothing else about it. The author's check of the spec's
    statements (rule 8) is not repeated. Specs written together are read together, by one reader
    started by whoever had them written, before any of them is ready. Each finding is answered: the
    spec is corrected, with the person where rule 12 makes the choice theirs or the correction changes
    a record or a goal, scope or contract they have been shown; or the finding is shown to be wrong; or
    the person accepts the spec with it open. The corrections are read once more, by themselves; what
    that finds, and anything not answered, goes to the person, not to another reading. Where nobody
    else can read it, the person is told so before they accept it. A fix's spec has no such reading.

## Hard stops

- Asked to record why a design was chosen, or which alternatives were rejected → stop; that is the
  project's decision record, and the spec points at it.
- Asked to write the code, the tests or the commit for a spec → stop, this skill writes only the spec;
  implementing a ready spec, its tests included, is `/pyhouse-delivery:implement`, under
  `delivery-change-contract`.
