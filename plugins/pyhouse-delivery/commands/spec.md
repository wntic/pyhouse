---
description: Write the spec for one change with the person who wants it — the questions, the file, every statement it makes about today's system checked before any code exists, and a feature's spec read by a reviewer that did not write it — and mark it ready only once the person has accepted it, each check has passed and each finding is answered
argument-hint: "[a sentence or two about the change, or the path of a draft spec to finish]"
---

Write the spec for one change, by the `delivery-spec` skill, with the person who wants it, check what
it says about today's system, and have a feature's spec read by someone who did not write it, before
anyone implements it.

**The skill holds the rules** — the sections, what goes into Contracts, when a spec is several, the
form a fix takes, what is checked before code, what another reads and what is frozen once the spec is
ready. This command drives the work. Load the skill first and work from it; restate none of it here,
and do not answer from memory.

## 1. Find what the project already says

- Read the repository's `CLAUDE.md` (and any file it imports) for where specs live. Read the specs
  already there for their numbering, language and the wording of their headings, and the decision
  records, where the project keeps them.
- Where the specs directory is not written down, ask once. Use the answer for this spec; this command
  does not write it into `CLAUDE.md`.
- `$ARGUMENTS` naming an existing draft → read it and continue from step 3 in that file, with what it
  lacks.

## 2. Ask about the change

- Start from `$ARGUMENTS`; empty → ask for a sentence or two about the change. Decide from it whether
  it is a fix or a feature, say which, and let the person correct it.
- Read the code the change touches before asking anything the repository answers: where it goes, who
  calls what it changes, what already exists. Ask the person what `delivery-spec` rule 12 leaves to
  them, in the form of rule 14, and keep what you decide yourself for step 3.
- When the work needs cutting into parts done one after another, say so and propose the specs it
  splits into before writing any of them; write the one the person picks.

## 3. Write the draft, and check what it says

Write the file in the specs directory, named the way the specs already there are, with
`Status: draft` — and its row in the index of specs, where the project keeps one (`delivery-spec`
rule 11).

Check each statement it makes about today's system as it is written, the way the skill names, and keep
the output of each check. A correction `delivery-spec` rule 8 makes the person's goes to them with the
draft, with the output and the correction proposed.

Show the draft to the person and take their corrections. With it:

- A check the skill holds for the person's yes — ask before running it, naming what it touches.
- A step the skill makes the person's that a check needs — ask them to run it and paste what came
  back. A step for after the change lands is not run now; it stays in the spec.

Check again only the statements that changed, once; whatever still fails after that goes to the person
as it stands.

Showing is done in the reply: what a tool printed reaches only you. A draft is shown by its path,
its goal and scope, its contracts and its behaviour list, or a fix's symptom, cause and regression
test, with the assumptions under them (`delivery-spec` rule 13); a diff the person asks for is
quoted in full, and a check's output in the lines that decide it.

## 4. Have a feature's spec read

A fix → step 5.

Start one `spec-reviewer` in **read** mode, given the spec's path, the repository root, and where the
decision records and the other specs are. Specs written together are given to it together, once the
last is drafted (rule 15); a run that wrote only some of them leaves them drafts and says in its report
that the reading is its caller's to start.

Where the type is not available in this session, start a general-purpose subagent and tell it to read
`${CLAUDE_PLUGIN_ROOT}/agents/spec-reviewer.md` and act as it. Where no subagent can be started, do not
read the spec in its place. A run that returned no `Read:` line is not a reading: start it once more,
and if that fails too, the spec was not read.

Answer each finding the way rule 15 says, asking what goes to the person in one message. The statements
the corrections added or changed are checked as in step 3. Then, where the spec was corrected, continue
that reviewer in **recheck** mode, once, with the findings and, for each correction, the text it
replaced and the text that replaced it — through `SendMessage` where the session has it, otherwise
started again.

## 5. Mark it ready, or leave it a draft

For a feature, show the person what the reading found — each finding in one line, with the correction
made or why it is wrong, and what is still open — or that it was not read and why, and the spec's text
where it changed since they saw it. Ask them to accept the spec as it now stands. Set `Status: ready`,
and the index's row where there is one, once the skill's rule for a ready spec holds. Otherwise it
stays a draft, and the report says what blocks it.

Report the file's path, one line per statement checked — how it was checked, and whether it held,
or that it is marked unchecked — and, for a feature, how many findings the reading made and how many
were corrected, wrong and accepted open, or that it was not read.
Leave the spec and its index row uncommitted. Where the person asks for the commit, it is a change of
its own, by the branching the repository records.
