# Decisions

Judgement calls made while reshaping this catalogue, each with its reasoning and how to reverse it.
Most were taken unattended, during work the maintainer had approved in outline but was not watching;
a few were taken after review and say so. They are recorded because the reasoning is the part that
does not survive in a diff, and because a decision nobody can find is one the next person re-litigates.

This file is not a changelog. It holds only choices that could defensibly have gone the other way.

A decision that reverses an earlier one, whole or in part, marks it in the same change: one bold line
under the earlier entry's heading, naming what no longer holds and the new entry's number. A reader who
searches reaches the earlier entry first, and nothing else there says it was reversed.

## Settled before execution began

### D1 — Keep the `flat-*` prefix; do not rename the family
Plan 05 costed three options and recommended keeping it. `meta-skill-author:286` already carries a
written decision to the same effect ("`flat-layered` keeps its name — it is the style anchor"), so a
rename would overturn a recorded decision, and the maintainer never asked for one. A rename must ride
with Plan 04 or not happen, so deferring it costs nothing later beyond a second restructuring pass.
**Reverse by:** taking Plan 05 option (b), which is fully costed in that file (32 files, ~262 `flat-`
tokens, 10 directories, 4 manifests).

### D2 — Apply the corrected slash form rather than deferring it
Plan 01 listed "confirm `/pyhouse-universal:naming` against a live install" as an open decision. It is
confirmed: a session with plugins installed lists their skills namespaced (`anthropic-skills:docx`,
`microsoft-docs:microsoft-docs`) while non-plugin skills list bare. Matches the documented behaviour.
**Reverse by:** reverting that one edit in `plugins/pyhouse-universal/skills/README.md`.

### D3 — Leave the upstream licence question alone
`coupling` is a port of `vladikk/modularity` (CC BY-NC-SA 4.0, `Disallow-Training: yes`); pyhouse ships
MIT. This is a maintainer decision, not an engineering task, and it blocks no plan. No file touched.

### D4 — Work on a branch, not on `main`
`fix/catalogue-remediation`. The repo's default branch is `main` and the maintainer is asleep; a branch
keeps `main` untouched and fast-forwards cleanly.
**Reverse by:** `git checkout main && git merge --ff-only fix/catalogue-remediation`.

### D5 — Commit per plan, not per edit
One commit per plan, each with a message naming what changed and why. Keeps the history reviewable and
lets any single plan be reverted alone.

## Taken during execution

<!-- appended as they occur -->
### D6 — Fixed `test-principles`' flat example instead of deferring it
**Superseded by D105.** The flat AAA example this entry fixed left `test-principles` with the flat tree.
Plan 01's own verification flagged `EntitiesRepository`, `record_batch(foo_filtered_table, "foo", …)`
and `entity_kinds_table` in a **universal** skill — source-project vocabulary, banned outright by
CLAUDE.md. The plan's Finding 4 triage had grepped only `myschema|packages/|services/|workspace` and
missed it. Rewrote the example with placeholder vocabulary (`FooRepository`, `bars_table`), preserving
the AAA point it illustrates. Deferring it to Plan 04 would have left a banned name in the universal
plugin across several commits.

### D7 — Fixed one routing edge the plan's census missed
`python-style/SKILL.md:21-22` routes to `hex-conventions` without naming the plugin — exactly the class
Finding 3 fixes, absent from its table. Applied the same treatment.

### D8 — Did NOT propagate `mycommon` into the four abbreviated placeholder enumerations
Plan 01's ripple tail asked for it, but its own Scope section says `meta-skill-author/SKILL.md` is not
touched and `CONVENTIONS.md` gets "one placeholder row only". Those enumerations are abbreviated by
design and defer to the table: `meta-skill-author:251` says to "read that file for the full set rather
than guessing at it". The authoritative row exists at `CONVENTIONS.md:126`. Adding the name to five
more lists is churn for a placeholder used once.
**Reverse by:** adding `mycommon` at `skills/README.md:6`, `:202`, `meta-skill-author/SKILL.md:251`,
`:263`, `CONVENTIONS.md:152`.

### D9 — Corrected a semantic regression the plan introduced
Plan 01 edit 1.4 built `_SRC_OUTSIDE_SCHEMA` from whole member *roots*, so the two firewall examples
swept each member's `tests/` tree as well as its `src/`. An integration test that legitimately names a
table object would have turned the firewall red. Rebuilt the constants to sweep source trees only
(`_SRC_DIRS` globbing `{d}/*/src`, plus `_SCHEMA_SRC`), which preserves the rule and its intent.

### D10 — Relabelled a stale example
`test-architecture-rule`'s `print(` example was headed "Hex example:" after the scaffolds became
standalone / multi-member. It uses the standalone constants, so it is now "Standalone example:".

### D11 — Left a cosmetic phrasing variance between two routing lines
Plan 01 committed "`hex-architecture` (in `pyhouse-hex`)" where plan 02's text would have written
"(in the `pyhouse-hex` plugin)". Substance identical; churning an already-committed line to match a
plan's wording is not worth a commit.

### D12 — `stripe` kept in `naming`, bounded by a note in `CONVENTIONS.md`
`CONVENTIONS.md` whitelists six technology names and bans product names; `skills/README.md:212-213`
separately sanctions `stripe` for `naming`. Two hand-maintained docs disagreed. Took plan 02's
recommended option: one bounded paragraph in `CONVENTIONS.md` permitting a named vendor used purely as
a disambiguation example, with explicit limits (never a subject; no rule, section or template may
depend on it; never travels into a path, package, env prefix or shipped identifier). `naming` untouched.
**Reverse by:** replacing `stripe`'s five uses in `naming` with a whitelisted technology name.

### D13 — Deleted the `dishka` and `uuid7` floor bullets rather than restating them
The `uuid7` bullet said "This catalogue does not use it" while `flat-schema-package` mandates
`uuid6.uuid7()` for every primary key — a false claim cannot be restated library-free, so it went. The
`dishka` bullet was a duplicate pointing the wrong way: `hex-project-setup:126` already states the same
floor fact in the family skill where that binding lives. Both replaced by the plan's library-free
bullet pair. Kept the pair rather than collapsing to one sentence, because the second carries an
obligation the single sentence loses (the floor is chosen once for the whole project).

### D14 — `python-style` is now exactly 500 lines; not splitting it
`meta-skill-author` rule 3 treats ~500 lines as the signal to split into sibling topic files. The file
landed exactly on it. Splitting is a structural change nobody asked for and would churn a file three
plans have just edited. Left whole and flagged: **the next addition to `python-style` should split it.**

### D15 — Deferred a scope question about `-> dict:` in test builders
Two test-helper signatures in `flat-test-schema-package` (`:53`, `:204`) are arguably caught by the new
record rule. Whether the rule reaches test builders or only production boundaries is a real question;
handed to plan 04, which rewrites that file.

### D16 — Added the literature attributions the plan's edit text omitted
Plan 05's option (a) exists so a reader can map this catalogue onto the literature, but its literal
edit named only the terms. Added "after Simon Brown" and "what Fowler calls", since the terms without
their sources do not do the job the option was chosen for.

### D17 — Deferred the `flat-layered` literature sentence to plan 04
Option (a) calls for one sentence in `flat-layered` too. That file is rewritten by plan 04, so the
sentence goes in there rather than being written into text about to move.

### D18 — Storage settings: engine factory, not a settings class per storage package
**Reversed by D23; its single-package reading superseded by D81.**
Plan 04 suggested `flat-persistence`'s single-service form carry its own settings class with a
`MYAPP_` prefix. That contradicts `flat-layered` rules 7 and 8 — a package below the process
definition importing settings, and two classes sharing one prefix. The single-service form is an
engine factory taking the connection string, with the process definition passing it down; the
own-settings-class case moved to the shared-distribution bullet under `## Other bindings`.

### D19 — `FooStorage` writes across two statements
**Superseded by D107.** Plan 04's `FooStorage` was single-statement, but it has to carry the "a write spanning more than one
statement is one transaction" rule and be the subject of the atomicity test. A single statement has no
atomicity to pin. Gave `record_batch` an ordinary parent-and-children shape in one `engine.begin()`.
This is not the deleted registry: no cross-service identity, no junction, no view, no kinds.

### D20 — The record rule reaches test code, but not a table-generic column mapping
**The table-generic mapping exemption superseded by D113.** Handed to plan 04 as an open question. A mapping passed to a `Table`-parameterised bulk helper is
genuinely data — there is no fixed field set for a type to declare. So builders keep a mapping return
but are annotated `dict[str, object]`, never bare `dict`; a builder constructing the service's own type
returns that type. `python-style` untouched.

### D21 — Bumped all three plugins and the marketplace to 0.2.0
Two skills were deleted and two renamed. Shipping that under the version consumers already installed
would silently change what a plugin contains. Plan 04 recorded the bump as unanswered; taken.
**Reverse by:** setting the four `version` fields back to `0.1.0`.

### D22 — Updated CLAUDE.md's "instances to unwind" paragraph
It named the two durable-execution skills and `python-style` as outstanding. Both are now done, so the
instruction was stale and would have misdirected the next agent. Rewritten to record what unwinding
looked like and that the list is clear. Verified `python-style`'s remaining library names are all
legitimate: a structured logger under a stack-named binding heading, and a driver exception used as
the example in a rule that reads without it.

## After the maintainer's review of D18

### D23 — D18 reversed: settings belong to the component, not to the service
D18 kept "a lone service has exactly one settings class", justifying it partly on `flat-layered` rule 7.
That justification was wrong — rule 7 forbids a module *below* the process definition importing
settings, which a component-owned class exposed as a factory does not do. The real constraint was rule
8's own "a lone service has exactly one", a house-style choice, and the maintainer's is the opposite.
Rule 8 now reads: every component that has configuration declares its own settings class in a
`settings.py` beside it, under its own prefix. `flat-persistence` gained the storage half.

### D24 — Stated the nested-prefix trap rather than banning nesting
The rewritten rule said "prefixes are disjoint" while its own template shipped `MYAPP_` and
`MYAPP_STORAGE_`, which are not disjoint — under pydantic-settings a field `storage_dsn` on the outer
class and `dsn` on `StorageSettings` resolve to the same variable, which is exactly the failure the
rule exists to prevent. The nested form is conventional and worth keeping, so the rule now states the
invariant precisely (no variable may satisfy two components' fields) and names the trap: either keep
the stems disjoint, or treat each inner segment as reserved in the classes above it.

### D25 — `@lru_cache` removed from `get_engine` too, not just `get_settings`
Same structural argument — one caller by construction — plus a stronger one specific to engines:
memoising on the connection string pins a live pool for the process lifetime, outliving the shutdown
path and any test that wants to dispose of it.

### D26 — `core/` flattened; the framework-guard exemption now names a module
`core/` was a category word of the kind `naming` rejects. Settings, logging and the guarded helper move
to the service package root. `flat-layered` rule 9's exemption used to be located by package and now
names a module by path, so it stays enforceable; the skeleton shows `durable.py` so the exemption has a
concrete referent. The workspace form keeps a shared package — only the lone-service form flattened.

### D27 — Strengthened `coupling`'s attribution; did NOT add a CC licence notice
The maintainer asked what the upstream licence requires. Position taken: the skill is this catalogue's
own expression of Khononov's *model*, not an adaptation of his *text* — copyright reaches expression,
not systems or methods — so MIT stands and no BY-NC-SA notice was added. Adding one would assert the
adaptation the repo does not believe it made, and would drag NonCommercial into an MIT marketplace.
What was done instead: named the book as the canonical source alongside the blog, stated plainly that
the model is his and this is a restatement, pointed readers at the book for what is only gestured at
here, and reworded the one clause that paraphrased the source closely ("drifting toward a ball of mud").
Recommended to the maintainer, not done here: a one-paragraph courtesy email asking permission, since
that repo offers commercial licensing and the author can settle it definitively.

## Portability audit — phase 0

### D28 — Drop `paths` from the flat skills (taken, pending execution in phase 2)
`flat-layered` teaches that package names are the roles this service chose; `flat-entrypoint` fires on
`**/ingest/**` and `**/jobs/**`. A project that follows the rule never triggers the skills that teach
it. `description` matching still works, so the cost is a slower match, not a lost skill.
**Reverse by:** shipping a prescribed skeleton and deleting the role-naming rule instead — the other
coherent position, but it changes what the family is.

### D29 — Deleted the `foo_parser` and `mycommon` placeholders
`foo_parser` forced every example into a `services/` + `packages/` workspace, which is the shape the
audit found re-growing after each pass. Its job — naming a distribution's own package — is `myapp`'s.
`mycommon` existed only to house the framework guard that phase 0 removed. Renamed the 19 uses:
`myapp` in the three test skills, and in `flat-monorepo`'s two-member tree `myapp/` plus the file's own
angle-bracket form `<second-service>/`, since one placeholder cannot name two members.

### D30 — Added `myframework` as a bounded exception to "technology names stay concrete"
The framework-wrapper rule needs a worked example that names a framework. Naming a real one makes the
rule that framework's rather than the project's — which is precisely how the vendor got into the
universal plugin. A technology a rule is *about wrapping* takes a placeholder.

### D31 — Dropped the per-member framework-wrapper override
`_FRAMEWORK_WRAPPER_BY_MEMBER = {"foo_parser": "durable"}` was an uncapped per-member allow-list in a
file whose rule 6 caps allow-lists at three, and it was legible only to someone who knew the source
repository. Rule 9's obligation — read the role from what the project declared, never from a directory
name — is carried by one constant per declared name.

### D32 — Let the agent update CLAUDE.md's placeholder paragraph
Out of the four fixes' stated scope, but it restated the old definitions, and it is what an agent reads
first — leaving it would have re-grown the defect phase 0 exists to remove.

## Portability audit — phase 1

### D33 — Left `exception-catalog` rule 15 family-shaped
**Closed by D94.** It reconciles the two families' upstream-failure class names (`UpstreamError` vs
`UpstreamUnavailableError`). That is a cross-family naming decision, not something a Django, library or
CLI reader needs, and it was outside the four defects phase 1 targets. Flagged rather than fixed.

### D34 — Compressed `python-style`'s logging prose instead of splitting the file
Phase 1's rewrite would have pushed it past the ~500-line split signal. Splitting would have moved the
allocation rule out of the auto-loaded `SKILL.md` into a sibling nothing loads by default, which costs
more than the length does. It sits at exactly 500 again — **the next addition to this file must split
it**, and that is now true for the second time.

## Portability audit — phases 2 and 3

### D35 — Engine test material went to a second sibling file, not into the entrypoint one
**Superseded by D50.** Folding `flat-test-run-function`'s engine-only test rules into
`flat-entrypoint`'s engine sibling would have put that file near 590 lines, past the split signal, so
the plugin carried two engine sibling files, one per owning skill. Both files are gone; the obligations
they held sit in their owning skills' `## Rules`, and there is no engine file left to merge.

### D36 — `flat-monorepo` stays in the flat plugin for now
**Superseded by D44.**
All nine of its rules survive a move to a universal `python-workspace`, and nothing in it is
flat-specific. Not moved, because it changes counts in nineteen places and three of its rules currently
lean on `flat-persistence` and `flat-test-integration-setup` for obligations a universal skill may name
only as examples. Stripped of its flat framing in place; the move is a clean follow-up.

### D37 — `flat-persistence` held at exactly 500 lines
Adding its relational precondition pushed it to 504. Bought the lines back from prose restating two of
its own rules rather than splitting — it is template-heavy and a sibling would need a "read this"
instruction the body does not want. **Third file now sitting on the split signal**, with `python-style`.

### D38 — Fixed the indexes myself after phase 2
Both hand-maintained indexes and the flat plugin manifest described the old shape. Phase 2 was
forbidden from touching `pyhouse-universal`, so it reported the four stale rows and I applied them.

## Portability audit — phase 4

### D39 — One placeholder ladder and one tenant claim, added to the vocabulary
**The placeholder ladder `Role.LOWER` < `Role.HIGHER` superseded by D278**: two roles with no order.
The auth pair carried two source projects' role ladders (`MEMBER/AGENT/ADMIN`, `ADMIN/COLLABORATOR`)
and two tenant names (`workspace_id`, `organization_id`), each with a "one app's model" disclaimer —
the audit's proof case for hedging-instead-of-placeholdering. Both replaced by `Role.LOWER` <
`Role.HIGHER` and `tenant_id`, and both added to `CONVENTIONS.md` as real placeholder rows, which is
the sanctioned route. `hex-application` was swept to the same spelling; it had been left out of phase
4's scope and would otherwise have disagreed with the pair.

### D40 — Kept 13 scheme-independent rules in `hex-restapi-auth`, not nine
My brief said "nine portable rules" from the audit's prose; the audit's own enumeration (1–9, 11–14)
is thirteen. Kept thirteen. Three of them name "the verifier" and are vacuous under the gateway
binding, where no verifier exists — they fire correctly under every other binding, and duplicating them
into two places would cost more than the vacuity does.

### D41 — Did not move the assert-strength recipes out of `hex-test-application-handler`
Phase 4's verdict is that four of seven are layer-generic and belong to `test-principles`, which owns
assert strength — and that the section heading duplicates `test-principles`' own heading verbatim,
which is the silent "a rule lives in one skill" failure. Real, but it is a rule-ownership question
rather than a portability one, and it was outside the phase. Recorded for a follow-up.

### D42 — Removed the last reference to a deleted placeholder
`naming` still illustrated env prefixes with `FOO_PARSER_`, months after `foo_parser` left the
vocabulary. Restated in terms of a distribution, a shared library, and a component's own segment.

## Residual defects (after the stop-hook check)

### D43 — `paths` removed from all eight test skills
An identical `paths: ["**/tests/**"]` on eight siblings narrows nothing — it selects no skill over
another, and costs a project whose tests live elsewhere the skill entirely. Same reasoning already
applied to the flat family; I had failed to carry it across. Descriptions were checked to confirm each
still distinguishes itself without the glob; none needed tightening.

### D44 — `flat-monorepo` moved to `pyhouse-universal` as `python-workspace`
All nine rules survive unchanged against a hexagonal member; nothing in it was flat-specific. Counts:
universal 9→10, flat 8→7, total still 42. Three cross-references that *required* flat skills were
handled individually — two restated in place, one deleted outright because it was **dangling**: rule 6
cited `flat-test-integration-setup` for a pytest rootdir trap that skill never mentions, and whose own
template does the opposite. Third fabricated pointer found this session.

### D45 — Assert strength returned to its owner
`hex-test-application-handler` opened a section under `test-principles`' exact heading while the
ownership table names `test-principles` the owner. Five layer-generic recipes moved there, stated
artifact-neutrally; two that genuinely depend on this skill's fakes stayed under a non-colliding
heading.

### D46 — Three files split into sibling topic files
`flat-persistence` 500 → 179 + SETUP/TABLE/STORAGE; `python-style` 500 → 400 + LOGGING; 
`hex-test-integration-setup` 490 → 176 + CONFTEST. Each sibling opens by declaring which numbered
obligations it binds, and each is reached by an explicit "read this" instruction — only `SKILL.md`
auto-loads, so a sibling nothing points at is invisible.

### D47 — Fixed a hard stop that named the wrong owner from inside itself
`hex-test-application-handler` carried a stop citing that same file by name and describing "(this
skill)" as the owner of capability fakes, which it is not. Drafted for another skill and pasted in; it
read as authoritative in both places while being correct in neither.

## The two structural questions

### D48 — `hex-restapi-route-contracts` folded into `hex-restapi-endpoint` (maintainer approved)
It was a modifier on one keyword argument of a decorator the endpoint skill already writes, and
produced no file. Folded as obligations into `## Rules` plus a sibling `CONTRACTS.md` for the tables —
not inline, which would have been 640 lines. The fold also removed a hand-copied duplicate of its
error-code table in `hex-restapi-auth/ROUTES.md`; that file now points at the single table and states
only the codes auth adds. Two copies of one table is the same defect as the two role ladders.

### D49 — Declined the regroup; renamed instead
The audit called `hex-test-discovery-invariants` "four unrelated files in a bag". Reading it, the skill
states a real unifying property in its own opening: none of these tests needs editing when an endpoint
is added or removed. `meta-skill-author` rule 5 permits one skill covering several artifacts a single
change always adds at once, which these are. Splitting would have minted two or three near-empty
skills — the granularity defect the audit was complaining about, not a cure for it.
What was wrong was the name: only the OpenAPI walk discovers anything. Now `hex-test-app-invariants`,
which passes `naming`'s identity-over-mechanism test — discovery is how one of the five gets its
inputs, and would have to change if that walk were replaced; the property would not.

## Removing the vendor SDK

### D50 — The engine binding was deleted outright, not rewritten against another engine
The two engine sibling files were 648 lines, 22% of the flat plugin, and the larger was bigger than the
skill it bound. Everything in them below the obligations was one vendor's SDK spelled out — the API the
model already knows — standing where the rules only this catalogue can supply have to be. The
obligations and the engine-neutral hard stops moved up into `flat-entrypoint` and
`flat-test-run-function` as subsections of `## Rules` and `## Hard stops` that state their precondition
and point at `flat-entrypoint` rule 1 for the earning test; everything else went with the files. No
replacement binding was written for a second engine, because a template that exists to show the shape
of an obligation is the defect being removed, not the thing to re-supply. These skills are meant to
drive code review, where a rule that only fires on one stack is noise.
**Reverse by:** restoring the two files from the commit that removed them and cutting the two
subsections back out; nothing else referenced them by then.

### D51 — Durable obligation 7 kept its loop shape, stated as a consequence rather than a shape
**Obligation 7 merged into durable obligation 6 by D107.** The obligation said the batch loop is "an unbounded loop with an explicit counter, never a bounded loop
with a trailing `return`", which reads as one engine's control flow. The reason underneath it is not:
where a run takes a continuation it never reaches the statement after the loop, so a loop bounded by a
count has its termination condition nowhere and dead code where it belongs. That is true of every
continuation-based engine, so the obligation now states the reason and lets the shape follow, and the
matching hard stop was reworded the same way. The alternative considered was dropping the clause with
the rest of the spellings — rejected because the mistake it catches is the one a reader who has never
run a continuation actually makes.

### D52 — `flat-persistence` partitions by store property, not by store category
Its precondition split "relational and transactional" from "a document store, a key-value store or a
vendor-managed index", which left no slot for a SQL store that is not transactional — a columnar
analytical store has tables and statements but no multi-statement transactions, no named unique
constraints, no conflict clause, and no guarantee that a write is readable when it returns. The
`## Other bindings` escape hatch missed it too: it offered `MERGE` or lock-and-check to a backend
without a conflict clause, and such a store has neither.

The category split was also wrong in detail — rules 6, 9 and 15 sat in the "presupposes relational"
bucket and hold for any store at all.

The precondition is now four questions about the store's properties, each naming the rules that lapse
when the answer is no, with rule 10 called out as holding everywhere while inverting its reason: a bind
-parameter cap is a ceiling, a columnar store's small-write penalty is a floor, and the constant is
named once either way. Nine rules hold for any store, SQL or not.

**Why properties rather than a profile table:** `hex-store-repository` uses profiles because its
vendors differ in *client shape*, and one row captures that. Here the vendors differ in *guarantees*,
and a reader needs to know which guarantee is missing to know which rule lapses — a profile name would
hide exactly the fact the rules turn on.

## The review half

### D53 — The reviewer is a command over a subagent, and not a skill
**Reversed by D200.**
The catalogue states the rules and nothing applied them to existing code. Three mechanisms were
available and the choice was argued from what each one does, not from taste.

A **subagent** holds the procedure. A review reads a diff, a tree and several `SKILL.md` bodies —
including ones loaded to settle scope and then discarded — and emits a handful of findings. In the
calling session that is thousands of lines spent on a paragraph, and the discarded rules stay resident
afterwards. Isolation is the argument, and it is about context rather than tidiness.

A **command** is the entry point, thin, modelled on `/choose-architecture`: it resolves the target and
renders what comes back, and holds no procedure of its own. Review has to be invoked deliberately
because its natural triggers — persistence, endpoint, repository — are the authoring skills' triggers,
so a description-matched reviewer would fire while someone was writing and compete for the same load.

**A skill was rejected.** It would have to either restate rules, which is the drift failure this
catalogue keeps finding, or carry procedure alone, which `CONVENTIONS.md` puts out of scope as
process-only. It would auto-fire during authoring. And it loads into the caller's context, which is the
cost the subagent exists to avoid. No skill was added, so the counts stay at 41 — universal 10, hex 24,
flat 7 — and neither index gained a row.

The ruleless property is kept by a mechanism rather than by discipline: a judgement the reviewer cannot
attribute to a numbered rule or a hard stop is reported as a **gap in the catalogue**, addressed to the
maintainer, never as a finding. The pressure to invent a rule has somewhere to go that is not the
review.

Three steps come straight from existing skills rather than from the reviewer. Scope is
`architecture-choice`'s, including its "neither" answer and the shapes it names as uncovered.
Applicability is `flat-persistence`'s pattern, D52's four store-property questions, generalised: read
the skill's own precondition, and hold the code only to the rules that survive it. The obligation/
spelling line is drawn by a section: the reviewer reads `## Hard stops`, `## Rules` and precondition
prose, and never `## Template(s)` — which makes D50's reason enforceable, since a rule that only fires
on one stack has no section left to be read out of.
**Reverse by:** deleting `plugins/pyhouse-universal/agents/` and `commands/code-review.md`, dropping
the `agents` key from that plugin's manifest, and reverting the paragraph in `CLAUDE.md`, the packaging
row and note in `CONVENTIONS.md`, the table row in `skills/README.md` and the section in `README.md`.

### D54 — `CLAUDE.md` described a `/commit` delegation that `.claude/commands/commit.md` never had
It said `/commit` "delegates the family detection to a `/style-review` command that is not in this
repo". No such call exists in that file, and family detection is meaningless here — this repository
holds no Python and no service. The two were also aimed at different subjects: `/commit` checks the
catalogue's own contract, while the review command checks a project that installs the catalogue. The
paragraph now says what each one's subject is and that they do not overlap. `/commit` was left alone;
wiring the new command into it would have pointed a Python reviewer at a tree of Markdown.

### D55 — Only `pyhouse-universal` was bumped, to 0.3.0
D21 bumped all three plugins together because all three changed. Here only one did. Bumping `hex` and
`flat` for an unchanged payload makes the version say something untrue, and nothing pins the dependency
by range. The marketplace's own metadata went to 0.3.0, since what it offers changed.

### D56 — What the reviewer cannot check, recorded rather than hidden
**Reversed by D200.**
The limits below are properties of the catalogue or of review itself, not defects in the artifact.
They are where a human still has to look.

**Only six skills state a precondition the reviewer can answer.** `flat-persistence` (four store
properties), `flat-entrypoint` and `flat-test-run-function` (the earned engine), `hex-project-setup`
and `hex-test-integration-setup` (a relational store backing a repository), `hex-restapi-endpoint` (a
size-cap middleware). For the other thirty-five, applicability is inferred from the skill's
`description` and its `## When to use vs. neighbours` routing, which is weaker evidence, and that is
where a false positive will come from. Each skill that grows an explicit precondition makes the filter
sharper; none of them needs one written for the reviewer's sake alone.

**Intent-based rules are not decidable.** `test-architecture-rule` already names the class — "no `Any`
*unless* at a true external boundary" — and the limit is the same for a reader as for a grep. The
reviewer can see the shape and not the justification, so a rule of this class is checkable only where
the code makes its intent explicit.

**"The rule two callers now share" is the migration signal `architecture-choice` names, and it is not
visible in a diff.** Detecting it needs the second caller, which is usually outside the target. A flat
service growing its first domain rule will read as compliant.

**A rule stated once but obeyed in many places is reviewed only where the target touches it.** Nothing
here audits a whole tree for a rule the diff did not go near; a tree review is a different, larger job
the command asks before starting.

**Silence has two causes and the header distinguishes them only partly.** "No findings" means the
applied skills found nothing; it does not mean the remaining skills would have found nothing had they
been judged applicable. The `Applied:` line is what a reader checks when the silence looks too quiet.

**The reviewer cannot review the catalogue.** Its criteria come from the skills, so a wrong rule reads
as compliance and a missing rule reads as silence. Gaps reported to the maintainer are the only channel
by which either surfaces, and they depend on a reader noticing something the skills do not state.

### D57 — The command is `code-review`, namespaced, not `style-review` (maintainer's call)
**Reversed by D200.**
It shipped first as `/style-review`, for two reasons that did not survive. The first was to fill a hole
`CLAUDE.md` named — which D54 then established had never existed. The second was a collision with
Claude Code's own `/code-review`, and a plugin command is namespaced: `pyhouse-universal:code-review`
cannot be confused with the built-in.

What decided it was that the short name misled a reader about scope in the direction that costs most.
"Style" reads as formatting and lint — which is precisely the half this reviewer *delegates*, to the
project's own checkers, on `test-architecture-rule`'s grounds. The half it keeps is structural: the
architecture family, layer boundaries and dependency direction, transaction ownership, boundary
translation, the error catalogue. Two of the forty skills it can apply are coding style in the narrow
sense. A name that advertises those two and hides the other thirty-eight stops the reader running it
before the commit that restructures a layer, which is the one commit it exists for.

The cost of `code-review` is the opposite over-promise — the name suggests bugs, races and
vulnerabilities, none of which it looks for. That is carried by the `description` on both the command
and the subagent rather than by the name, and by a `## What this is not` section in the command, so a
clean report is never read as "the code is correct".
**Reverse by:** renaming the command file and the six references listed under D53.

## Versioning

### D58 — `python-versioning` is a new universal skill, not an edit to `python-packaging`
**The root-`__version__` occupant superseded by D74.**
An audit of all 57 files under `skills/` found four fragments touching versions, every one a *token*
rather than a rule: `__version__` named as the sole permitted occupant of an application root
(`python-packaging`, `hex-architecture`), two inert `version = "0.1.0"` lines in `python-workspace`
templates, and one `semver` mention about `plugin.json`. Bump semantics, tags, release notes,
single-sourcing and "what counts as a breaking change to a Python distribution" had **zero** coverage,
so `meta-skill-author`'s duplication stop does not fire and neither does its description-overlap stop.

Four rules it would have restated are referenced instead, each opened and confirmed present first:
what the compatible surface *is* (`python-packaging`, "a distributable package's root *is* its public
API"), retiring a published identifier (`naming`'s frozen-contract list), `code` stability
(`exception-catalog` rule 3), and `__version__` in a root (`python-packaging` rule 6). What this skill
adds in each case is the same missing half — *which bump that forces*.

The catalogue already stated how to **read** someone else's version: `hex-project-setup` block A says a
dependency floor names a known breaking boundary, never a recency guess. It said nothing about
producing your own. That asymmetry is what the skill closes, and the consuming rule stays where it is —
a universal skill may cite a family skill only as an example, so the routing edge names the plugin.
**Reverse by:** deleting the skill directory and reverting one Index line, one README table row, one
ownership-table row and the six counts.

### D59 — Bound to canonical PEP 440, and the SemVer spellings deliberately left out
The obligations are SemVer's clauses 1 and 4–8, which are ecosystem-neutral. The *spellings* are not:
a hyphenated pre-release and a `+` build label are both invalid in a Python version field, and the
failure mode is the dangerous one. Verified by executing builds rather than from recollection —
`version = "1.0.0-alpha.1"` ships as `1.0.0a1` under both common backends with **zero** warnings, and
`1.0.0-1`, a legal SemVer pre-release ordered *below* `1.0.0`, normalises to `1.0.0.post1`, which orders
*above* it. The sort order inverts silently. Meanwhile `1.0.0-alpha.beta` and several of SemVer's own
spec examples fail the build outright. So the skill states canonical form as an obligation (rule 3)
rather than leaving it to the template, because a non-canonical string is either rewritten into
something else or rejected, and which one you get depends on the string.

**No sibling file was written for the PEP 440 tables**, though the research filled one. That is D50's
lesson applied before the fact: a spec the model already knows, spelled out at length, would stand
where the rules only this catalogue can supply have to be. Only the traps that change what a reader
*does* survive, as rules 3, 4, 5, 12 and four hard stops. The skill is 199 lines.

### D60 — The catalogue's four version fields are correct as they are
Applying the new skill to this repository: `pyhouse-universal` 0.4.0 against `pyhouse-hex` and
`pyhouse-flat` at 0.2.0 looks like drift and is not. Each plugin is installed independently, so rule 13
applies — members version independently, and lockstep is right only where one artifact ships them all.
D55 reached the same answer from the other direction, before the rule existed to name it.

Tags are the exception: one artifact does ship all three, so the tag names the marketplace version
rather than any plugin's. `## Releasing` in `CLAUDE.md` states this. **No tags were created** — the
repository has none, and cutting the first one retroactively picks which commit gets to be `v0.4.0`,
which is the maintainer's call and not reversible once pushed.

### D61 — Commits are Conventional Commits, because the type decides the release
The repo's own commit rules were a verb table and a length limit — good prose discipline that carried
no machine-readable claim about what a change *was*. `## Releasing` had just introduced three rows
(major on a skill removed or a rule reversed, minor on a skill added, patch on a correction that
changes no obligation) and nothing connected a commit to a row, so the next number was argued at
release time from memory of what had landed.

Conventional Commits closes that: `feat` is the minor row, `fix` is the patch row, and `BREAKING
CHANGE` is the major row, so the version is read off the commits since the last tag. The type is
therefore load-bearing, not decorative, and a mistyped commit proposes the wrong number.

Two choices the specification leaves open were made deliberately. **Descriptions are lowercase** —
the spec says casing is not case-sensitive except `BREAKING CHANGE` and advises only consistency, so
this is a house choice and is written as one. **A skill plus the index entries it forces takes the
skill's type**, `feat`, never `docs`; the atomic-commit rule already made them one commit, and
splitting the type would be the same defect in another spelling.

The verb table went. It existed to push `Update X` toward `Refactor X`, and the type now carries that
distinction in a position a tool can read. What survived is the requirement underneath it — a
description specific enough to understand without the diff.
**Reverse by:** restoring step 4 from the commit that replaced it and cutting the paragraph added to
`## Releasing`; nothing else reads the types yet.

### D62 — `/commit` ships in a new `pyhouse-git` plugin, not in `pyhouse-universal`
**That the plugin ships no skills superseded by D68.**
The repository already had a private `/commit` in `.claude/commands/`, whose step 2 checks the
catalogue's own contract and is meaningless anywhere else. What was wanted was a *shipped* command
anyone can install, which is a different artifact with a different subject.

It does not belong in `pyhouse-universal`. That plugin is Python house style, and a commit convention
is language-independent — it holds in a Go repository. More decisively, `pyhouse-universal` is a
dependency of both family plugins, so shipping the command there would mean installing `pyhouse-hex`
for Python skills and silently also changing how commit messages get written. `CONVENTIONS.md` already
pointed at the answer: process belongs under a separate prefix if it is reintroduced.

`pyhouse-git` therefore depends on nothing and is depended on by nothing, which is what lets it be
installed alone and lets the catalogue be installed without it. It ships **no skills**, so the
catalogue's counts and both indexes are untouched at 42.

**Why a command and not a skill.** A skill would auto-fire on description match, which is the right
mechanism for a rule an agent should follow unprompted — but this is a procedure with side effects on
the repository, and a procedure that runs because a description matched is a procedure nobody asked
for. The same reasoning that kept the code reviewer out of a skill in D53 applies here. A skill
carrying the convention without the staging procedure is a reasonable future addition, and is the
obvious candidate for "what else goes in this plugin".

**Starting at 0.1.0, deliberately.** By `python-versioning` rule 9 that withholds the compatibility
promise, which is honest for a plugin whose contents are expected to grow. It stops being honest once
something depends on it.

### D63 — The private command stopped restating the spec
**That the private command points at `commands/commit.md` superseded by D68.**
With the shipped command carrying the Conventional Commits template, scope rule, breaking-change form
and description rules, the private one held a second copy — the exact drift failure this catalogue
keeps finding in its own skills. Its step 4 now points at `plugins/pyhouse-git/commands/commit.md`,
which is in this tree and so cannot dangle, and keeps only what is genuinely the repository's own: the
mapping of types onto catalogue artifacts, where `feat` means a skill rather than "a capability".
D61's table moved there rather than being deleted; the spec mechanics around it went.

### D64 — The shipped `/commit` is neutral on merge strategy but refuses to be neutral on choosing one
A commit written by the command survives to the mainline under a merge commit and is discarded under a
squash, where the request's title becomes the message instead. The command covered neither, so a team
that squashes would have got a conventional history up to the moment the first request title was
written by someone who thought the commits were what counted.

Neutrality is right on *which* strategy — merge policy belongs to the repository, and the command
ships to repositories it will never see. It is wrong on whether to pick one. Mixing does not break
version derivation, which was the worry worth checking: the strongest type in a range decides the bump
identically under both. What it breaks is the enforcement point, which sits on the request title under
one strategy and on each commit under the other, so a repository allowing both needs both checks and
usually has one. The section therefore states both, states that either is fine and both together is
not, and tells the reader to detect rather than assume.

This is `architecture-choice`'s posture applied to a different question — decline to prefer, refuse to
let the choice go unmade and unstated.

### D65 — The commit-msg hook is POSIX `sh`, and lives in `git-hooks/`, not `hooks/`
`hooks/` is Claude Code's own plugin convention and means its hook system — PreToolUse and the rest —
which is a different mechanism from a git hook entirely. A git hook placed there would be read by
neither, or by the wrong one. `git-hooks/` says which kind it is and collides with nothing.

POSIX `sh` rather than Python, because the plugin installs into repositories that are not Python
projects and a hook that needs an interpreter the repository does not have is a hook that gets
deleted. `grep -E` throughout for the same reason: basic `grep`'s alternation is a GNU extension that
BSD does not carry reliably, which `test-architecture-rule` had already established for this
catalogue.

**What it deliberately does not enforce.** No type allowlist by default — specification rule 14 says
types other than `feat` and `fix` may be used, so rejecting `perf` out of the box would reject a valid
commit. The allowlist is opt-in through `pyhouse.commit.types`. What is enforced by default is
structure, the blank line before a body, the uppercase `BREAKING CHANGE` token, and a 72-character
subject; only the last is a house choice rather than the specification, and it is configurable.

Merge, revert and `fixup!`/`squash!`/`amend!` subjects are skipped: git writes them itself or a later
rebase consumes them, and a hook that rejects `Merge branch 'develop'` is a hook that teaches people
`--no-verify`. The escape hatch is documented for the same reason — a hook that cannot be bypassed
gets deleted rather than fixed.

Verified against 27 cases before shipping, accept and reject, including the 72/73-character boundary.

### D66 — Installing shared is recommended, with the catch stated rather than buried
**That every contributor runs the command by hand, and that the command only asks for it in a setup script, superseded by D243.**
`.githooks/` plus `core.hooksPath` puts the hook under review and gives everyone the same one, which
is why it is the recommendation. But `core.hooksPath` is per-clone configuration: every contributor
runs one command, or the hook protects nobody. The command says that out loud and asks to be added to
whatever setup script the repository already has, because the failure mode here is silent and looks
exactly like success.

The command also refuses to report success on a copy — it runs the installed hook against a message
that must be rejected and one that must pass, and shows both. A hook installed without its executable
bit, or shadowed by an existing `core.hooksPath`, exits 0 on everything and reads as working.

**The gap it names rather than hides:** a local hook cannot see a squash merge, where the mainline
message is the request title. That check belongs in CI or the forge's settings, and the command says
so when it installs into a repository that squashes rather than leaving the impression the mainline is
guarded.

### D67 — Versions corrected to one bump per plugin per release, and `v0.5.0` cut
`## Releasing` says a plugin's next number is read off the commits since the last tag, and the
commits since `v0.4.0` had instead bumped versions as they landed, and inconsistently: one `feat`
moved the marketplace to 0.5.0 and created `pyhouse-git` at 0.1.0, a second `feat` bumped nothing,
and a third moved them to 0.6.0 and 0.2.0. The marketplace reached a number no release had earned, and
0.5.0 existed only in a manifest that no tag ever carried.

Applied as the rule states, per plugin, strongest change since `v0.4.0`:

- **marketplace 0.5.0** — it now offers a fourth plugin, which is a minor change to what it offers.
- **`pyhouse-universal` 0.4.1** — under-bumped, not over. It had four touching commits and was still
  at 0.4.0. All four are corrections that change no obligation — a manifest field the schema rejected,
  a list completed with `python-versioning`, two index lines — so the strongest is a patch.
- **`pyhouse-git` 0.1.0** — never released, so this is its first release, whatever its manifest said.
- **`pyhouse-hex`, `pyhouse-flat` 0.2.0** — nothing touched them.

The correction took `chore`, which triggers no bump of its own; a version fix that proposed a further
version would be the same defect again.

`## Releasing` also restated the current numbers, which is how it came to say the marketplace was at
0.4.0 while its manifest said 0.6.0, and to count four version fields when there were five. It no
longer restates them; it says to read the manifests, and it now states the one-bump-per-release rule
explicitly, since the rule was implicit enough to be missed three times in one range.
**Reverse by:** not possible for the tag — a pushed tag is immutable, and a correction is the next number.

### D68 — The convention moved out of `/commit` into a `git-commit-message` skill
D62 named it as the obvious next addition: a skill carrying the convention without the staging
procedure, because a skill is how an agent follows a rule unprompted and a command is how it runs a
procedure someone asked for. An agent writing a commit message by hand, or through any command but
`/commit`, had no convention in context at all.

The skill **takes** the convention rather than copying it. It lived in `/commit`'s step 4 and its
merging section, and leaving it there beside a new skill would have been two copies — the drift D63
fixed once already, one level up. So the rules moved and the command kept only procedure: stage, read
the diff, find out the repository's practice and merge strategy, compose by the skill, commit. It went
from 143 lines to 69. The merging section split along the same line — *that* the convention holds
wherever the surviving message is written is a rule and went to the skill; *how to find out* which
strategy a repository uses is procedure and stayed.

**The prefix is `git-*`**, mapping to `pyhouse-git`, and the name is `git-commit-message` rather than
`git-conventional-commits`: `naming`'s identity-over-mechanism test — the skill's subject is the
message, and Conventional Commits is its binding, with a changelog-fragment workflow named as another.

**One rule is deliberately stated twice.** That a commit which is not a release does not touch the
version is `git-commit-message` rule 2 and is also in `python-versioning`. Neither plugin can depend on
the other — `pyhouse-git` is installed in repositories with no Python in it — so neither can point at
the other as the owner. They are worded from different sides, the commit's and the number's, and
`CLAUDE.md` says in so many words that this is not a duplicate to delete.

**No version was bumped.** Adding a skill is a `feat`, so at the next release `pyhouse-git` goes
0.1.0 → 0.2.0 and the marketplace follows — in the release commit, once, per D67.

The skill's worked example was run through the `commit-msg` hook it describes before shipping, and
passes. A skill whose own example its own enforcement rejects would have been worse than none.

### D69 — The reviewer reads commit messages, and only for what can still change
**Reversed by D200.**
A commit range carries messages as well as code, and `git-commit-message` makes each message's type the
record a release is computed from, so a mistyped message is a wrong version waiting to be cut. The
reviewer now checks messages against that skill, as a second axis independent of the architecture
family, and only where `pyhouse-git` is installed — a convention held from memory is no better than a
family held from memory.

**The hook checks shape; the reviewer checks meaning.** The `commit-msg` hook cannot see the diff, so it
can never say whether `feat` is true. The reviewer can, and that is all it adds: the type against the
diff, a version edit outside a release, an unmarked break, two changes in one commit, and a scope,
casing or trailer the practice does not use.

A trial run over `v0.4.0..v0.5.0` shaped three clauses the first draft lacked:

- **Practice is the one in force when the commit was written.** Conventional Commits was adopted
  *inside* that range, and "take the practice from before the range" flagged every commit after the
  adoption for following it. A commit that changes the convention and records it where contributors
  read now sets the practice for what follows, and a commit written before a convention is not held
  to it.
- **A published message is reported only for what a release will misread** — a wrong type, an unmarked
  break, a version edit nothing undid. A pushed message cannot be reworded, so a finding about its
  scope or casing is a finding nobody can act on.
- **A hard stop is its rule's trigger, not a stricter rule.** `git-commit-message`'s "the description
  needs 'and' → stop" would have flagged a hook shipped with its own installer, which rule 6's
  exception allows. This holds for every skill, so it went into step 3, not the commit section.

The trial also reported one gap, which is left open on purpose: nothing owns versioning an artifact
that is not a Python distribution. That is outside what this catalogue is for, and `git-commit-message`
rule 2 already stops the version edit in any language.
**Reverse by:** removing `## Commit messages` and the `Commits:` header line from the reviewer, and the
range clause from `/code-review`.

### D70 — `/release` computes the number and cuts nothing unasked
With every commit's type a record of the release it earns (D68), the next version is arithmetic on the
history, and arithmetic is what a command should do rather than a person at release time. `/release`
takes each commit since the last tag, classifies it by `git-commit-message`'s table, attributes it to
the members whose directories it touches, applies the strongest classification once per member, and
moves the aggregate after them. That is the whole of D67's correction done mechanically, so it cannot
be done per commit again.

**Whether to release is not in the history**, so the command proposes and stops. It cuts — one
`chore(release)` commit editing only the named version fields, and an annotated tag — only on an
explicit yes, and pushes only when asked in so many words. An agent may suggest a release and never
cut one: a pushed tag is irreversible, and "the task looks finished" is not a release decision.

Three defaults, each overridden by a rule the repository states for itself:

- **Below 1.0.0 a break bumps the minor, and 1.0.0 is never proposed.** `python-versioning` rule 9
  makes reaching 1.0.0 the act of making a promise, which no commit type can decide.
- **A commit it cannot classify is listed and asked about, never guessed.** An under-counted break
  ships as a compatible release, which is the one error the whole scheme exists to prevent.
- **It writes no release note.** `python-versioning` stops a note generated from the commit log; the
  tag annotation names the bumps and is not a note.

It lives in `pyhouse-git`, not `pyhouse-universal`, because nothing in it is Python — a manifest may be
`package.json` or `Cargo.toml` — and `pyhouse-git` depends on nothing.

`CLAUDE.md`'s marketplace rule said the aggregate moves "when a plugin's minor does", which left a
patch-only release with no number for its tag. It now moves by a patch then.
**Reverse by:** deleting `plugins/pyhouse-git/commands/release.md` and its mentions in the indexes,
the manifest, `git-commit-message`'s neighbours and `CLAUDE.md`.

### D71 — `git-branching` states what holds under every strategy, and binds the lightest
The git plugin covered what a commit says and how a release is cut, and nothing covered how a change
travels between them — yet an agent branches, rebases, force-pushes and deletes branches constantly,
and each of those is where work is lost. `/release` already stopped on "not on the branch releases are
cut from" with nothing to tell it which branch that was, and `git-commit-message` rule 9 said to pick a
merge method without saying how.

**No strategy is named as correct.** GitHub Flow, trunk-based development and GitFlow are all legitimate,
and a skill that picked one would fail the portability test and be a manual the model already knows.
The rules are what holds under all three — one releasable mainline, the method recorded once, the
short-lived branch, history made true before landing and never rewritten after it, deletion only of
what landed. The template binds the lightest, short-lived branches with every commit kept, and the
other two are `## Other bindings`. GitFlow's extra branches are rule 7's exception, earned by a release
that must stabilise while work continues or by an old line still maintained.

**Rule 5 is "history someone else may have built on", not "pushed history".** The stricter form forbids
cleaning your own request branch after pushing it for CI, which is the ordinary case; the lease is
what keeps the looser form safe.

**Rule 4 is the reason keep-every-commit works.** Under it every branch commit lands, so a `fix` to a
`feat` on the same branch would record a defect no release carried. Folding it with `--fixup` is the
curation a squash would do, done by whoever still knows what each commit was. The template spells the
fold `GIT_SEQUENCE_EDITOR=: git rebase -i --autosquash`: run against git 2.39.5, `--autosquash` without
`-i` exited successfully and left the `fixup!` commit in place — it takes effect without `-i` only from
git 2.44. The `commit-msg` hook was run against `fixup!`, `squash!` and `amend!` subjects and accepts all
three, so fixups remain usable wherever it is installed.

**Rule 8 carries a precondition, as `python-versioning` does.** A maintenance branch is earned only
where something runs a version other than the latest; for a service deployed from its newest tag
that never happens, and every fix ships as the next number.

`/release` now takes the mainline from the repository's record, and routes its release commit through a
request where the mainline takes changes no other way. `/commit` offers a branch before committing
onto such a mainline.
**Reverse by:** deleting `plugins/pyhouse-git/skills/git-branching/`, its index rows and counts, and the
pointers in `git-commit-message`, `/release` and `/commit`.

### D72 — A pre-release review, fixed in verified batches rather than by hand
Before the catalogue was used on real projects, eight read-only agents reviewed it: five against the
portability gate plugin by plugin, three for how the skills fit together (citations and ownership,
conflicting rules, an end-to-end walk of five project shapes). About a hundred findings came back. The
portability problem an earlier review had fought — one project's engine and names hard-wired into
rules — was essentially gone; what remained was **template code that did not run against the library it
binds**, skills contradicting one another where a template met a universal rule, and a few coverage
gaps. The import checker could not see the first kind: every import resolved, and the code still failed.

The fix ran as batches that owned disjoint files, each on its own branch, each checked by a second agent
that had not written it and rebuilt the templates into a real project — mypy strict, the test suites
against real Postgres, MinIO and Qdrant containers, migrations up and down, and mutations proving a test
goes red on the defect it claims to guard. A final verification assembled every template of each family
into one project. What that last step found is the lesson worth keeping: **templates reviewed one skill at
a time pass; templates copied together did not** — five settings classes named and never defined, a
repository that did not satisfy its own port, a response schema without the field every test asserted.
**Reverse by:** nothing to reverse; the decisions it produced are D73–D78.

### D73 — The house interpreter floor is 3.13, a choice rather than a consequence
`python-style` claimed 3.10 was the floor and that nothing in the catalogue needed more, while templates
used `StrEnum` and `datetime.UTC` (3.11). The floor is now 3.13 and stated as a house choice — one floor
means every template runs as pasted — with `type` aliases replacing `TypeAlias`. A project may raise it,
never lower it. The commits carry `!`: a project on 3.10–3.12 that complied no longer does. *(Narrowed by
D79: the floor applies to new projects, an existing one below it is not a violation, and the
templates type-check from 3.12 — "every template runs as pasted" overstated what 3.13 buys.)*
**Reverse by:** lowering the three settings in `python-style`, both setup skills and `python-workspace`,
and rewriting the 3.11+ forms in templates.

### D74 — One class per module is capped by a test, not a list of exceptions
Every new multi-class case had to argue its way onto a list. `python-packaging` now states a test:
several classes may share a module only when all are declarations (no state, not injected, no
lifecycle), they change as one closed set, and the module is named for the set. A class with behaviour
always has its own module. Two allowances remain: a private declaration that never leaves its module,
and a module whose name a framework dictates (Django's `models.py`), which is what makes the universal
skills read correctly on a framework tree. An application's root `__init__.py` now stays empty — a
module-level `__version__` read is building something at import — which supersedes the root-`__version__`
occupant D58 refers to. The flat catalog became the module `exceptions.py` for the same reason.
**Reverse by:** restoring the two-item list in `python-packaging` and the root-`__version__` carve-out.

### D75 — Swallowing is defined, and compensation is its one named exception
Three skills could not be satisfied at once: `hex-patterns` swallowed a failed undo with `pass`,
`exception-catalog` forbade swallowing, `LOGGING.md` let only the stopping scope log. `exception-catalog`
now defines swallowing — catching a failure and neither re-raising it nor logging it as the scope that
stops it — so a loop that logs a failed run and carries on is stopping, not swallowing. Best-effort
compensation is the one case where a scope that re-raises also stops a second failure: it logs one
warning for the failed undo and re-raises the original. A `*_best_effort` method that drops its own
failure is a hard stop. An upstream rejecting the service's own credential is an `UpstreamError`;
`UnauthorizedError` is for a credential the service's caller presented.
**Reverse by:** deleting rule 15 (was 16) and the subsection from `exception-catalog` and the matching section of
`LOGGING.md`.

### D76 — Names that denote a role are not vague nouns
`naming`'s vague-noun stop fired on `…Handler`, `…Result`, `…Payload` and "`Service` anywhere" — names the
families require. It now lists the role suffixes an architecture defines and allows them when the subject
is present and the class plays the role; a framework-defined word (`Manager` on a Django manager) is
allowed on the same terms.
**Reverse by:** removing the role-suffix section and its hard-stop carve-outs from `naming`.

### D77 — A service with no invariants that answers HTTP is flat, and flat can now be set up
`architecture-choice` sent a service with no invariants to flat and said a flat service "may expose a small
HTTP surface", yet flat had no HTTP entrypoint and hex refused the service — the most common internal
service had no home. `flat-entrypoint` gained an HTTP shape: a thin framework wrapper around the same run
functions, errors rendered once, templates in `HTTP.md`. `architecture-choice` now routes a service that
serves requests over data it stores without rules of its own there. The flat family also had no setup
skill, so `flat-project-setup` was added (pyproject, toolchain, dependency floors each justified by a real
break, the Alembic bootstrap); the catalogue is 45 skills.
**Reverse by:** deleting `flat-project-setup` and the HTTP shape, and the routing sentences in
`architecture-choice`; restore the counts.

### D78 — Templates name the vendor they bind, and one aggregate has one shape
The client-style store template used a `store_sdk` that was Qdrant with the name removed, down to its
port — unrunnable, and a vendor disguised as generic. It now binds `qdrant-client` under a heading that
says so *(superseded by D79: the vector-store binding is removed)*; key-value stores get their own narrower port (`IFooArchive`, now `IBazRepository` — D79) because they cannot answer the
aggregate port's queries. Across the hex family `Foo` is `Foo(id, name, bar_id)` in every template *(superseded by
D108: `Foo(id, name, note)`, with no reference to `Bar`)*, every
settings class a template constructs has a body and a provider, and settings are constructed at exactly
three composition roots (the container, the migration environment, the test infrastructure) *(D79 names
them by role instead, since a hex service need not have a migration environment)*.
**Reverse by:** not advisable — each of these was a template that did not run as copied.

### D79 — The vector store leaves, and optional adapters stop spreading through the base
D78 answered a disguised vector store by naming it. That fixed the disguise and kept the thing
disguised: a vector index is a workload most services never have, and naming it honestly made it
spread — a template, a port, settings, a container binding, session fixtures and contract tests across
the hex family. It was the durable-execution engine's mistake again, one level down. The reason it
survived two rounds of review is the lesson worth keeping: the reviewers flagged the disguise; the fix
plan decided to bind the vendor; every later verifier then checked the work **against the plan**, so
each round made the vendor more complete and none asked whether it belonged. **A plan's decisions
are held to the portability gate themselves, not only the text that carries them out** — a later
verification re-gated every decision and found two more to narrow.

- `hex-store-repository` keeps one non-relational binding: the Redis key-value form. A search index,
  vector or full-text, is a bullet under its `## Other bindings`.
- The key-value example holds a third placeholder aggregate, `Baz`, behind a narrower
  `IBazRepository` — `Foo` and `Bar` are relational in every other template, and one aggregate in two
  stores is what `hex-store-repository` rule 1 forbids. `Baz` is a new row in `CONVENTIONS.md`.
- The same spread came through the two files every hex project copies. `hex-wiring`'s container
  template bound every adapter the catalogue defines, and the root integration conftest wired a blob
  store into `real_app` *(D108: the base now ends at the per-test `container`, and `real_app` is itself the REST
  add-on)*. Both are now a relational **base**: each optional adapter carries its own
  container binding in the skill that owns the adapter, as JWT already did, and its test fixtures are
  an add-on section of the integration conftest that a project adds only when it has that store.
- Settings are constructed at composition roots named by role — the process's container, any tool that
  loads configuration outside it, test infrastructure — with the migration environment as the usual
  example, because a hex service need not have a relational store at all.
- The 3.13 floor is a house choice for new projects. The claim that templates stop being correct below
  it was false (they type-check and lint under 3.12), and an existing project below it is no longer a
  violation; a floor is raised deliberately, never lowered.

**Reverse by:** reinstating a vector binding would need a workload that most projects share, which is
the bar it failed; the base/add-on split reverses by folding each adapter skill's binding snippet back
into `CONTAINER.md` and the conftest's add-on sections back into its base.

## The flat family, after a service was generated from it

Several of this round's rules were written against defects in a service an agent generated from the
flat templates. Where the skills spoke, it followed them verbatim; where they were silent — what a
second store looks like, what a component with settings looks like, what a run may hold while it runs
— it improvised. This round closes those silences, renames what the catalogue had named against its
own rules, and records why. The entries describe each failure as the rule states it, not the service.

### D80 — The flat data-access class is `FooRepository`, not `FooStorage`
`naming` gives the class that owns a record's data access the suffix `Repository`; the flat family
called it `FooStorage`, and nothing recorded why — D19 used the name without deciding it. The only
difference from the hex case is that no port stands in front, and the suffix names the role, not the
port. `naming` now says so: `Repository` with or without a port, the `I` only on a port, and
`FooStorage`/`FooStore`/`FooDao` a second word for one concept. The module is `foo_repository.py`,
the topic file `REPOSITORY.md`, the test `test_foo_repository.py`. `StorageUnavailableError` and
`StorageWriteRejectedError` keep their names: they name a failure of the store, not the class. The ban
reaches only the class owning a record's data access: an adapter for one capability is named for what
the capability does, so hex's `S3FooStorage` behind `ICanStoreFoos` stays, and `naming` says so *(superseded
by D108: the S3 adapter template is gone, and `naming` states the exception with no vendor in it)*.
**Reverse by:** renaming the class, module, topic file and test back, and removing the flat sentence
and the widened table row from `naming`.

### D81 — The data-access package is named for its technology, one per store
`src/myapp/storage/` answered one store and left the second unanswered, and an unanswered question is
answered by improvisation (D88) — a second store's settings and connection added to the first's
package. The package is now named for the
store — `postgres/` — which makes the second one obvious (`clickhouse/` beside it, with its own
settings, connection factory and migration history), and `flat-layered` rule 4 and `flat-persistence`
rule 17 state it. The settings follow: `PostgresSettings`, `get_postgres_settings()`, `MYAPP_POSTGRES_`.
This supersedes the single-package reading of D18; the settings class inside the package that D18
moved out came back earlier and stays.
**Reverse by:** renaming `postgres/` back to a role name and deleting rule 17 and its hard stop; the
second-store question then has no answer again.

### D82 — A configured external system is a package holding its client and its settings
The process's `Settings` carried `foo_api_url` and `foo_api_timeout_seconds`, fields of a component
that is not the process — the thing `flat-layered` rule 8 forbids, in its own template. The client is
now `services/foo_api/` with `foo_client.py` and `settings.py` (`FooApiSettings`, `MYAPP_FOO_API_`),
and the process's own class holds only the process's fields, possibly none.
**Reverse by:** folding the two fields back into the process's `Settings`, which reinstates the
contradiction with rule 8.

### D83 — The client is handed one pooled transport, and a token is refreshed
The client built its own HTTP client inside each method: a new connection per call, no pool, and a
stub reachable only by patching the library. `FooClient` now takes an `httpx.AsyncClient`, which the
process definition builds once and closes when the process ends (`flat-layered` rule 14); a test
builds the same client against a stub base URL. A credential with an expiry is refreshed on the
transport, once, on expiry or rejection (rule 15): a login token cached for the process's life passes
every short test and fails the first run after it expires.
**Reverse by:** giving the client `base_url` and `timeout_seconds` again; the pool and the refresh
obligation go with it.

### D84 — Migrations are data at the distribution root, one directory per store
Revisions sat under `migrations/versions/`, a layout with no room for a second store's history, which
leaves the second history to land wherever the author guesses — inside the package under `src/`, run
by a hand-written loop, among them.
`alembic.ini` stays at the distribution root with `script_location = %(here)s/migrations/postgres`;
another store's history goes in `migrations/<store>/`, applied by a tool that speaks it, and a
hand-written runner is allowed only where no tool fits and must do what one would — record applied
versions, apply in order, stop at the first failure, never run twice at once (`flat-persistence`
rule 20). The first wording demanded a lock the store provides, which some stores lack; the exclusion
may equally come from the tool's own lock or from the deploy — one migration job per deploy, never
every replica at start-up. It also put the runner in the package and the files at the root, which a
built wheel does not ship together, so the history now ships with whatever deployable applies it and a
runner takes the directory as a parameter.
**Reverse by:** pointing `script_location` back at `migrations` and deleting rule 20; hex keeps its
own `migrations/versions/` either way, since a hex service's second store is a separate question.

### D85 — No empty baseline on a greenfield chain
Both setup skills wrote an empty `0001_baseline` so the chain had a root. Alembic needs no such root:
`upgrade head` and `downgrade base` succeed on an empty chain, and the first real revision gets no
parent. The empty revision was a no-op every database replays forever. A baseline now exists only over
a schema that already exists, holds that schema as frozen hand-written DDL, and is stamped on the
databases that have it. `flat-project-setup` and `hex-project-setup` state it in their own words.
**Reverse by:** restoring the empty template in both setup skills; nothing else depends on it.
**That each setup skill states it in its own words superseded by D165** (the root of a migration chain is stated once, in `persistence`).

### D86 — The linter bounds function size and complexity, with the thresholds written down
Nothing in either setup skill measured a function's size, so an oversized one passed every check. Both
setup skills now select C901 and PLR0911/0912/0913/0915/0917 with every number written: complexity 10
(McCabe's published ceiling), 12 branches, 6 returns and 50 statements (pylint's long-standing
defaults), and arguments capped twice — 5 positional, 7 in all — because a keyword-only argument names
itself at every call site; the flat bulk-write helper takes three positional and four keyword-only,
which is the shape the split permits. Numbers equal to the tool's default are written anyway, as the
line length is, so they do not move when the default does. A function over a bound is split, never
suppressed. Module length has no lint rule and stays a review matter.
**Reverse by:** dropping the codes and the two tables from both setup skills, with flat rule 11 and
hex rule 10.

### D87 — Revision files ignore the statement count, and nothing else
A revision's body is generated DDL — one statement per column and constraint — so a wide table trips
PLR0915 with no function to split. Both setup skills exempt that one code per file for revisions
(`migrations/**/versions/*.py` in flat's layout, `migrations/versions/*.py` in hex's). Complexity,
branches and arguments stay on: a revision with branching logic is still authored code.
**Reverse by:** deleting the per-file line and the sentence beside it in both skills.

### D88 — Templates are copied, so they show a house pattern and the common variants
**Rule 16 superseded by D95.** An agent copies a template verbatim — comments, constants and all — and improvises wherever a skeleton
is silent. `meta-skill-author` now states it three ways. Rule 4: a
template is copied, not read, so a comment in it must be true in the reader's file; the API a version
floor relies on qualifies, which is why `flat-project-setup` rule 3 keeps its reason beside the floor,
and only explanations of the template itself go to prose. Rule 15: a template shows the house pattern
around a minimal vendor call, never the vendor's manual. Rule 16: a skeleton shows the common variants
— a second store, a component with its own settings — one line each, because an unasked question gets
answered by improvisation.
**Reverse by:** deleting rules 15 and 16 and the comment clause of rule 4; the skeleton lines they
justified can stay.

### D89 — What a run holds while it runs is bounded, whatever triggers it
Four failure modes share one cause — the family said what a run is, never what it may hold while it
runs: a whole upstream source loaded into memory and deduplicated with an in-process set; a progress
marker written while the rows it confirms still sit in a buffer shared with another unit; a local
position file overwritten in place, its unreadable remains caught inside the loop's guard so the
process stays up doing nothing; and a fan-out whose first failure cancels every other unit.
`flat-entrypoint` rules 10 to 13 state the four obligations — bounded memory, marker after data, atomic local state read at startup, fan-out that awaits every unit and fails after.
The loop guard moved to its own module, `entrypoints/containment.py`, and names the run it contains.
`flat-persistence` states where its columnar write floor meets rule 11, since that floor is the pressure
that pooled units in one buffer: a buffer spans units only if each unit's marker follows its flush.
**Reverse by:** deleting rules 10 to 13 and their hard stops; the defects they name come back
unflagged.

### D90 — Deduplication belongs to the store, and a cursor carries a total order
**The collapse by the normalized key, and `list_after` as the worked case, superseded by D107.** Two more, both in data access: looking up which rows already exist before writing each chunk — a round
trip per chunk that still admits the duplicates two concurrent runs write — and paging a table by
timestamp alone, which silently skips every row sharing a timestamp at a page edge, and a batch shares
one. `flat-persistence` rule 18 leaves deduplication to
the store's write-time conflict clause or merge-time engine; rule 19 orders a resumed read by a total
order and carries all of it in the cursor. `FooRepository.list_after` is the worked case, and
`flat-test-persistence` pins it across a page edge inside one timestamp.
Rule 18 then gained two clauses (the `LEAST`/`GREATEST` spelling reduced to one sentence by D107). An earliest, latest or aggregated column (a first-seen time) is
resolved by the conflict clause's `LEAST`/`GREATEST` or a merge engine that aggregates — a generated
service had looked rows up before every insert only to keep a first-seen time. And inputs sharing a key
are collapsed by it before the statement: Postgres refuses to update one row twice in one statement
(SQLSTATE `21000`), and `record_batch` given `alpha` and ` ALPHA ` failed as `StorageUnavailableError`.
`record_batch` collapses by the normalized key, last one winning, and `flat-test-persistence` rule 13
pins it. The "no conflict clause" bullet no longer offers lock-and-check, a read-before-write rule 18
forbids; such a store carries rule 12 as a `MERGE` or leaves resolution to merge time.
**Reverse by:** deleting rules 18 and 19, `list_after` and its test.

## Generality pass — templates reduced to what most services have

### D91 — No family-wide exception catalogue; one generic template in `exception-catalog`
`flat-layered`'s `CATALOG.md` defined six classes with hard-coded `http_status` for a family where an
HTTP entrypoint is optional, and `exception-catalog` carried a flat template and a hexagonal one with
eight example classes — a universal skill holding family material. Exceptions are a language-level
concern: `exception-catalog` now shows one stdlib template (the root with `code` and `context`, two
bare subclasses) and `http_status` as an optional field added where the service has an HTTP
entrypoint. Every family template imports only the class it raises from the reader's own
`exceptions.py`; the one reader of `http_status` is the HTTP boundary. Every rule is kept; rule 6 now
speaks of any added field, and rule 13's worked example follows the new subclass.
**Reverse by:** restoring `CATALOG.md` and its pointers in `flat-layered`, `flat-entrypoint`,
`HTTP.md` and `REPOSITORY.md`, and the two templates in `exception-catalog`.

### D92 — The fan-out and shared-wiring templates are rules only
`FANOUT.md`, its test template in `flat-test-run-function` and `entrypoints/wiring.py` were each added
as a template for one defect a generated service showed; most flat services fan out over nothing and
run one process definition. `flat-entrypoint` rules 13 and 14 stay as written; `flat-test-run-function`
rule 7 is one sentence, and its fan-out hard stop is deleted. The loop and the HTTP process definition
build their client and engine directly and dispose the engine in a `finally`.
**Reverse by:** restoring `FANOUT.md`, the fan-out test template and hard stop, and the `wiring.py`
template with the loop and HTTP process definitions importing from it.

### D93 — The client template is one call, with no pagination loop
`FooClient` had a cursor-paging generator beside its single fetch — one upstream's shape. It is now one
method, `fetch_foos`, translating transport and parse failures at the boundary, and `run_once` writes
what that one call returns. Bounded memory stays `flat-entrypoint` rule 10, stated in one sentence
beside the run function; the template no longer accumulates, so it no longer needs to show how.
`flat-test-service-client` and `flat-test-run-function` test that one call and nothing more.
**Reverse by:** restoring `fetch_pages` and the per-page loop in `run_once`, with the paging tests.

### D94 — `exception-catalog` rule 15 deleted; the rules after it renumbered
It reconciled `UpstreamError` with a flat `UpstreamUnavailableError` that no skill defines since D91,
and its "no `http_status`" contradicted `flat-entrypoint`'s `HTTP.md`. Closes what D33 left open. Rule
16 (swallowing) is now rule 15, and the citations of it moved with it. Rules 13 and 14 lost their HTTP
walk-through and RFC-7235 detail to the HTTP owners; the family table became one sentence; the
compensation code block is `LOGGING.md`'s alone.
**Reverse by:** restoring the rule as 15 and renumbering swallowing back to 16.

### D95 — `meta-skill-author` rule 16 reversed: a skeleton carries only common lines
"Show the common variants — a second store, a component with its own settings" pulled every skeleton
toward the one sample those variants came from. A skeleton now carries only lines most services of its
family have; a variant is one line marked with the condition that earns it, or one sentence of prose.
Supersedes rule 16 as D88 stated it.
**Reverse by:** restoring the "common variants" wording in rule 16, its hard stop and both indexes.

### D96 — The review criteria live in `.claude/review/QUESTIONS.md`
Earlier reviews graded skills against `meta-skill-author`'s format and one sample application. The
criteria — generality first, deletion a finding — are one repository file that `/review-skills`, the
reviewer agent and `CLAUDE.md` point at; no shipped skill names it.
**Reverse by:** deleting the file and the pointers to it, and reviewing against `meta-skill-author`
alone.

### D97 — `python-workspace` rule 9 folded into one sentence
"Infrastructure with its own schema owner gets its own datastore" was a rule most workspaces never
reach. It is now one sentence in the paragraph on members sharing a store, which keeps the
`compose down -v` hard stop backed; the rule and its compose walk-through are gone, and rule 8 applies
only where a member resolves settings files against the working directory.
**Reverse by:** restoring rule 9 and pointing "rules 1–8" back at 1–9.

### D98 — The framework firewall is `flat-layered` rule 9's, in standard form, with no template
`test-architecture-rule` rule 9 lost its framework-wrapper walk-through and its multi-member framework
constants, and a copy of that template briefly sat under `flat-entrypoint` shape 2. Both are gone. Rule 9
of `flat-layered` holds for any framework, HTTP included, and is enforced by a standard-form firewall
that forbids the framework's import outside the declared wrapper package; only an earned engine adds its
one allow-list entry, the guarded helper of durable obligation 8. `test-architecture-rule` rule 9 keeps
the general obligation — a role's name read from a declared constant, one constant per name.
**Reverse by:** restoring the framework constants and test to `test-architecture-rule` and pointing
`flat-layered` and `flat-entrypoint` back at it.

### D99 — Each family lists what is worth a firewall in its own architecture skill
The two "What is worth a firewall" lists in `test-architecture-rule` were family material in a
universal skill. The hex list is under `hex-architecture` rules, the flat list beside `flat-layered`'s
import contract; `test-architecture-rule` says in one sentence where each family keeps it. `print(`
left both lists — it is the linter's (ruff `T201`), and the skill's own hard stop forbids restating the
linter — and the allow-list example became `sys.exit(` outside the entry point.
**Reverse by:** moving both lists back under `test-architecture-rule` `## Rules`.

### D100 — `CONVENTIONS.md` "Read models" removed
It was guidance for a skill that does not exist, and `hex-application` already owns the read-model
versus write-model rule. The README backlog entry for a read-model skill went with it.
**Reverse by:** restoring the section and the backlog entry.

### D101 — `coupling`'s worked example is a library's public surface
The shared-schema monorepo example taught one repository shape as the case the rule is easiest to see
in. A library's public surface against its internals is a case every reader has, needs no workspace and
no store, and leaves the monorepo as one of the cases the same counterbalance decides.
**Reverse by:** restoring the shared-schema monorepo example.

### D102 — The hex logging table lives in `hex-architecture`
Which layer logs is a fact about the hexagonal layers, so the table moved from `python-style` to
`hex-architecture` (*Who logs, by layer*), with a checkable rule and a hard stop. `python-style` keeps
the universal log-once rule and the level guide in `LOGGING.md`; `hex-restapi-app`, `hex-test-domain`
and the catalogue README point at the table's new home.
**Reverse by:** moving the table, its rule and its hard stop back to `python-style`.

## Universal owners — settings, the toolchain and the test constitution

### D103 — `python-settings` owns settings from the environment
Settings rules sat twice, in `hex-wiring` (with `SETTINGS.md`) and in `flat-layered`, worded
differently and each applicable to every Python program. They are one universal skill now;
`hex-wiring/SETTINGS.md` is deleted, `hex-wiring` keeps where a settings class is built and bound, and
`flat-layered` keeps that a configured component is a package with its own class, built by the process
definition. Where the two disagreed, flat's rule won: **a tunable with no single right value carries no
default** (rule 5), hex's defaulted pool sizes having been one deployment's tuning frozen into a
template. So the relational store's pool sizes are required, and pre-ping is not a setting at all — the
engine factory passes it literally. `DbSettings`, the engine and the relational repository
binding moved to `hex-persistence/REPOSITORY.md`, beside the adapter that reads them, so the base
container binds no store — every store's binding now lives with its adapter, as the add-ons' already
did. Rule 15 (a value chosen per invocation is an argument, not a setting) is new: a CLI tool is in
scope, and there the confusion is the common one.
**Reverse by:** restoring `hex-wiring/SETTINGS.md` and the settings halves of `hex-wiring` and
`flat-layered`, defaulting the hex tunables again, moving `DbSettings` and the relational binding back
into `hex-wiring/CONTAINER.md`, and deleting `python-settings` with its index lines and ownership row.

### D104 — `python-toolchain` owns the configuration every distribution carries once
The src layout, the ruff selection and its written thresholds, the sanctioned suppressions, strict
mypy, the line length, development dependency groups and the dependency-floor discipline were stated
in both `hex-project-setup` and `flat-project-setup`, and a library or CLI tool with no family had no
home for them at all. They are one universal skill now. The family setup skills keep only what differs
by family — which libraries each role brings with the floors their own templates rely on, and the
migration bootstrap. The inline type-ignore policy is `python-style`'s (**Type suppressions**:
fix first, an ignore is the last resort and names its code and reason); `python-toolchain` owns only
the per-package missing-stub override. With that, flat's blanket ban on any inline `# type: ignore` or
`# noqa` under `src/` is gone: lint suppressions are the closed list `python-toolchain` rule 5
sanctions (D106), and type suppressions follow `python-style`.
**Reverse by:** restoring the toolchain blocks to both `*-project-setup` skills, restoring flat's
inline-suppression hard stop, moving the type-ignore policy back beside it, and deleting
`python-toolchain` with its index lines and ownership row.

### D105 — `test-principles` is family-neutral
The constitution carried two family trees and two substitution ladders, so a library, a CLI tool, or a
project with one family plugin installed read half a skill about something it did not have. The hex
tree moved to `hex-test-integration-setup`, which now maps the whole hex suite and names the skill that
writes each file. The flat tree was deleted rather than moved: `test-principles` states where tests and fixtures sit,
and each flat test skill names the file it writes. The two ladders merged into one five-rung ladder whose
port-fake rung is conditional — taken where the architecture defines a port, skipped where it does
not, never a reason to create one. The autouse set is closed at three: the safety guard, the schema
setup and the isolation reset. HTTP interception was reconciled: every happy-path test asserts the
route it exercised was hit, on that route's own call record, never by requiring every stubbed route to
be called — `flat-test-service-client`'s first happy-path test now does exactly that. General rules on
assert strength and literal expected values moved in from the family test skills.
**Reverse by:** restoring both trees and both ladders to `test-principles`, removing the tree map from
`hex-test-integration-setup`, and restoring the all-routes-called form of the interception rule.

### D106 — The base container binds no feature; setup triggers key on owning the schema
A review of D103–D105 found template lines most services would not have. The hex base container now
binds no store and no feature: `ExportSettings`, its package and the tunable's provider are gone from
`hex-wiring/CONTAINER.md`, and the tunable's binding is an add-on beside the tunable value object in
`hex-domain-model`; the unit-of-work factory binding moved to `hex-patterns` under its implementation,
with one rule left in `hex-wiring` — a unit of work is bound as its factory callable. The base's
handler provider says where `IFooRepository`'s binding comes from, and the numbered docstrings that
copied the skill's ordering into a reader's code are gone. `python-settings` rule 5 gained a CLI
exception — a program its users run may ship a documented tunable default — and its hard stop narrowed
to deployables; the dotenv read became conditional, since a CLI tool run from arbitrary directories
reads none. The migration tool and bootstrap in both setup skills are triggered by owning the schema of
a relational store, not by having one, so a service that only reads a table carries no migration tool.
`python-toolchain` rule 5 sanctions one suppression everywhere and lets the family setup skill that
lays a migration bootstrap sanction the two migration ones, whose rationales now live there.
`flat-layered`'s settings template is gone in favour of `python-settings`', named in one sentence.
**Reverse by:** restoring `ExportSettings`, the tunable provider and the unit-of-work section to
`hex-wiring/CONTAINER.md` and removing their add-ons from `hex-domain-model` and `hex-patterns`;
dropping the CLI exception from `python-settings` rule 5; keying the migration tool back on having a
relational store; moving the migration suppressions back into `python-toolchain` rule 5 as a list of
three; and restoring the settings template to `flat-layered`.

## The flat family, reduced to what most flat services have

### D107 — The flat skeleton, entrypoint, persistence and tests cut to the common case
**The directory written for another reader as an external system with its own package superseded by D277**; the atomic write stays.
A generality review walked the flat family through its test services — a queue consumer that stores
nothing, a nightly report job, a webhook receiver, a CLI-triggered export, a crawler with two stores —
and found one sample application's shape throughout. The skeleton in `flat-layered` now holds only what
most flat services have, with packages at the package root: no `services/`, `ingest/` or `jobs/`, the
external system's package named for it (`foo_api/`), the run function a module named for its work
(`foo_sync.py`), `containment.py` only where a process outlives one run, and `entrypoints/` only where
there is more than one process. The service's own record has a non-nullable key and no labels; a
directory written for another reader is an external system with its own package. In
`flat-entrypoint` one run per process, started by an external scheduler, is the default; a loop is the
same run repeated, and only a process that outlives one run is guarded, sleeping on an interval read
from settings. A contained unit returns for redelivery up to a declared limit and then goes to a dead
letter, its effect idempotent (rule 15); a file another reader collects is written atomically (rule 12).
Durable obligations 6 to 8 — the continuation's carried values, the empty-batch end and the public
batch ceiling — are merged into 6, which keeps the first two and drops the ceiling a test had to read;
the old 9 to 13 are 7 to 11. The HTTP shape is
one route receiving a body and handing it to one run function, with no upstream client in the HTTP
process, and the framework's validation failure rendered as the catalogue's `InvalidPayloadError` —
first named `InvalidRequestError`, renamed because it collided with SQLAlchemy's exception of that name.
`flat-persistence` is one table and a repository with `record_batch` alone: `list_after` went, rule 19
staying as a rule and its test becoming conditional on a run that pages, because most flat services
never walk their own table; the record's `reference` is a `FooReference`, a distinct type over `str`
wrapped at each mapping point, because `python-style` makes an identifier issued elsewhere one;
`normalize_reference` is gone because it silently merged keys the source tells apart by case, the key
now stored as it arrives, and the read-back helper and the atomicity test are stated as conditional on a
write that spans statements (D19's parent-and-children write is gone). The integration conftest lost
its external-database mode, now one `## Other bindings` bullet carrying its own guard, and a store
another project owns gets no migrations — the suite creates its schema from metadata. The test skills
follow: no filter test, the aggregate asserted as `RunResult`, the containment test only where a
process outlives a run, the HTTP test driving one body-receiving route, and the batch-loop tests
matched to durable obligation 6, with the public-loop-constant rule gone. A later pass in the same
review left the redelivery limit and dead letter to the broker's own configuration, scoped to units a
broker delivered; had no transaction span two stores; dropped the client's failure-injection subclass
for a transport failure; and replaced the startup-state recovery message with one sentence.
**Reverse by:** restoring the flat skill files, their indexes and the `python-toolchain`,
`flat-project-setup` and `naming` sentences from the commit before this one, renumbering the durable
obligations back to 13, and removing the superseded markers on D19, D51 and D90.

## D108 onwards

### D108 — The sample application leaves the hex family
**The blob-store add-on superseded by D109.**
The generality review that cut the flat family (D107) walked the hex family through its test services —
a CRUD REST service with one aggregate, a queue-driven service, a gRPC service with two aggregates and
no auth, a service with no relational store — and found one sample application under the placeholders.
It is gone: the `Foo`→`Bar` foreign key and its `bar_id`/`bar_ids` fields and filter, the audit trail
(`IAuditRepository`, `AuditEvent`, `domain/audit/`), the xlsx export and its settings and tunable, the URL
canonicalizer with its value object, the S3 and idna adapters, the framework-free run function in
`hex-patterns`, the date-range filter, `caller_id` on every command, CORS in the app shell, a `413`
advertised by default, the `/bulk` route and attachments. `Foo` is `Foo(id, name, note)` — `note` so a
PATCH test has an untouched field to check — and `Bar` is a second aggregate of the same form, named and
never templated. Where the caller is authenticated, the entrypoint sets a `caller_id` from whatever
authenticated it, stated in one sentence where commands are defined. The caller identity is the
issuer's opaque subject, a `str`, and a rank exists only where a route gates on one; JWKS is an
`## Other bindings` bullet. The unit-of-work example writes one `Foo` and one `Bar` over `foos` and
`bars`. A tunable value object carries no default (`python-settings` rule 5). The Redis key prefix is
a module constant in the adapter. The engine, session and connection factories moved out of
`hex-conventions` to sit beside their store skills — `hex-persistence`'s `REPOSITORY.md` and
`hex-store-repository` — leaving `hex-conventions` the factory names. The capability adapter has one
template, the HTTP gateway; the SDK-client and pure-CPU forms are prose. The base integration conftest is
framework-free and ends at the per-test `container`; `real_app` is the REST add-on, and the blob-store
add-on names its settings class by role. Registering a status a middleware emits moved to
`hex-restapi-app`, which owns the middleware.
**Reverse by:** restoring the hex skill files, their indexes, the `naming`, `python-style` and
`flat-test-integration-setup` examples from the commit before this one, and removing the superseded
markers on D78, D79 and D80.

### D109 — The hex family uses the universal catalogue and states what a transport-free service needs
**The one worked enum with a method superseded by D278**: roles carry no order and no method.
A second pass over the hex family (D108) moved its remaining sample shapes to the universal owners and
reduced them to obligations. The exception root is the project's own `MyappError` from
`exception-catalog`, never a family-wide `DomainError`; in a hexagonal service the one catalogue lives in
`domain/exceptions.py`, and `hex-restapi-app` names the classes the shell and the routes add, each with
its optional `http_status` and each only where something raises it. The auth templates are rank-less by
default — `CurrentUser(id)`, a verifier requiring `sub` alone, `get_current_user` alone — and `Role`,
its claim arm, `ForbiddenError` and `require_role` sit in one *Rank apps only* block, where `Role` is
also the catalogue's one worked enum with a method (the duplicate templates in `hex-domain-model` and
`hex-test-domain` are a sentence each). The relational delete has no in-use branch; the FK translation
is a rule that applies where another table references this one. `hex-architecture` states the
non-HTTP entrypoint obligations as rules: a per-operation scope, one catching scope rendering off the
exception's attributes, acknowledgement after the handler returns, and a create safe to repeat under
at-least-once delivery. A port declares only what some handler calls; a PATCH field the client may
clear distinguishes absent from null; `caller_id` is persisted only where the aggregate records an
owner or actor. The base composition root carries one handler line. The blob-store test add-on and the
`/info` invariant test are gone: the key-value add-on is the worked store add-on, and a health or info
endpoint is tested like any endpoint. The page-size default is the filter's alone.
**Reverse by:** restoring the hex skill files and the `README.md` index line from the commit before
this one.

### D110 — Logging is its own universal skill, `python-logging`
`python-style` held three subjects — typing, logging, comments — and its `description` ran to about 900
characters listing all three, the "two skills wearing one name" pitfall `meta-skill-author` names. Its
`## Logging` section, the logging rules and hard stops, and the sibling `LOGGING.md` moved into one new
universal skill, `python-logging`, as a single `SKILL.md` (about 210 lines, so no sibling): the event
shape, levels, who logs an error, the failed undo under compensation, configuring once at the entry
point, a distributed package that configures nothing, what never reaches a log line, and a program's
stdout result as output rather than a log. Its trigger names the code that reports, not the word
"log" — a `print` for progress, an `except` that records a failure, setup in a CLI or a library. The
rules were renumbered 1–6 (`python-style` 10, 11, 17, 18, 12, 13 in that order), moved verbatim but
for rule 6, which now leaves the `context` ban to `exception-catalog`, its owner;
`python-style`'s remaining rules 14–16 became 10–12, and its `description` now covers typing and
comments only. The move was also a review: the template shrank to the one event line, marked as the
application binding; the bulk-import `bind` block, the failed-undo code block and a repeated passage
went; and the hard stop that duplicated the log-and-re-raise one went, as did the two
`exception-catalog` hard stops restating it. The ownership table in `meta-skill-author` gives logging
its own row; every pointer to `python-style` about an event's shape, and the two citations of its old
rule 17, now name `python-logging` (rule 3), while a pointer asking *which layer* logs names
`hex-architecture`, which owns that table. Universal goes from 12 to 13 skills, the catalogue from 47
to 48.
**Reverse by:** moving the body of `python-logging` back under `python-style`'s `## Logging` (the
binding, examples and level guide into a sibling `LOGGING.md`), restoring its rules 10–13, 17 and 18,
its logging hard stops and its three-subject `description`, deleting the `python-logging` directory,
repointing the references, the ownership row, both indexes and the counts, and restoring the deleted
template lines, code blocks and hard stops from the commit before this one.

### D111 — Settings are built by calling the class; no factory function that only returns it
`get_foo_settings()`, `get_postgres_settings()`, `get_foo_api_settings()` and `get_settings()` each
returned their class's no-argument construction and added nothing. The obligation behind them is
`python-packaging` rule 8 — nothing is built at import time — and calling the class inside the function
that composes the process meets it. The settings templates in `python-settings` and `flat-persistence`'s
`SETUP.md` declare the class alone; the process definitions in `flat-entrypoint` and its `HTTP.md`, and
the migration environment in `flat-project-setup`, call `FooApiSettings()`, `PostgresSettings()` and
`Settings()` where they build the rest. `python-settings` rule 13 says the root constructs each class
once and that a factory function is written only when it adds something — a cache, assembly from
several sources — with a hard stop for an uncached one outside the composition root; a container's
provider method is the composition root and stays. When to cache a factory is `python-packaging` rule 8
alone, and its "yes" example is the class called inside `main()`. `flat-layered` rules 7 and 8,
`flat-persistence` rule 14 and the hard stops that named a factory say "build" or "construct", and the
`flat-layered` sentences restating rule 7 or `python-packaging` rule 8 are gone. A module-level instance
stays forbidden. The hex family was already this shape — its provider methods call the class — and its
prose now says "settings provider" rather than "settings factory".
**Reverse by:** restoring the factory functions, their `__all__` entries and the call sites, and the
wording of the rules, hard stops and hex prose above, from before the change that added this
entry.

### D112 — The test engine drops its pool-liveness opt-out, and `/commit` points at the placeholder table
`flat-test-integration-setup` rule 9 told the suite to turn off the pool's per-checkout liveness check
against its own container (`pool_pre_ping=False` in the conftest template); `hex-test-integration-setup`
had already lost the same opt-out. It is a small per-checkout saving with no correctness stake, which
is not worth a rule, so it is gone from flat too: rule 9 and the argument are removed, and both families
build the test engine without a test-only pool setting. It was the last rule, so nothing was renumbered,
and no skill cited it. The production `pool_pre_ping=True` in `hex-persistence` and `flat-persistence`
is unchanged. Separately, step 2 of `.claude/commands/commit.md` still listed `foo_parser` among the
placeholders a diff is checked against, after D29 deleted it, and lacked `Baz` and `myframework`. A copy
of the table goes stale with every row added to it, so the step now points at the `CONVENTIONS.md`
placeholder table instead of listing it. Dropping rule 9 is typed `fix`: it withdraws an obligation no
conforming project breaks on, so nothing a reader carries needs to change.
**Reverse by:** restoring rule 9 and `pool_pre_ping=False` in `flat-test-integration-setup` from the
parent of the commit that removed them; the `/commit` pointer is not reversed on its own.

### D113 — The repository builds its own chunked upsert; the table-generic `bulk_upsert` is gone
**The chunked write as the template superseded by D142.**
`flat-persistence` shipped `bulk_upsert(conn, table, rows, conflict_columns, update_columns)` in
`engine.py`, a table-agnostic helper carried over from the application the first skills were written
from. The obligations it bound are the house pattern — one multi-row statement per chunk (rule 9), a
chunk size held as a named constant below the driver's bind-parameter cap (rule 10), an explicit
conflict resolution with a declared update set that never holds the key (rule 12) — and the generic
helper was not: its mapping-typed rows needed an exemption from `python-style`'s declared-record rule
(D20), and six of the persistence tests exercised the helper rather than the class a caller uses.
`FooRepository.record_batch` now builds its own `insert … on conflict do update` per chunk from the
collapsed `Foo`s, the column mapping built inline so no function returns a record-shaped dict; the
update set is spelled from the statement's `excluded` row. `_CHUNK_SIZE` is computed in the repository
module from the cap and `len(foo_table.columns)`, and the constructor takes a keyword-only `chunk_size`
defaulting to it. The batch is optional: a method taking one `Foo` runs one statement with no cap, chunk
constant, collapse or loop, and rules 9 and 10 bind only where a method takes a batch. With a second
repository class the cap moves to `engine.py` as a public `BIND_PARAMETER_CAP`; otherwise `engine.py`
holds the engine factory alone, and a hard stop forbids re-extracting a table-generic write helper. The
unused `_to_foo` left the template and is named in prose for a class that reads. `flat-test-persistence`
has one template, the repository's: the update set from both sides in one test (the name changed, the
minted id kept), the chunk boundary and the in-batch duplicate marked as batch-only, and the
translation. The plain-insert constraint test is gone; test rules 2 and 3 apply where the translator
branches on a constraint's name, rules 5, 6 and 13 are conditional on their case, rule 8 points at
`test-principles` reliability rule 5, and a third restatement of "expect the catalogue exception" is removed. Rules 9
and 11 no longer name a helper, rule 10 computes from the written table's width rather than the widest
table's, and rule 12 says the write rather than the caller names the columns. No persistence obligation
changed; the mapping-builder exemption D20 granted is withdrawn, which is breaking for a project that
carried the helper.
**Reverse by:** restoring `bulk_upsert` and its `__all__` entry in `SETUP.md`, the `record_batch`
call to it, `_to_row` and `_to_foo` in `REPOSITORY.md`, the table-contract template and the row-builder
paragraph in `flat-test-persistence`, and the helper wording in `flat-persistence` rules 9–12, its tree,
its description, its hard stops and the neighbour lines in `flat-test-integration-setup` and
`flat-test-run-function`, from the parent of the commits that added this entry, with D20's
superseded marker removed.

### D114 — `python-logging` sends a CLI's diagnostics to stderr, renders per sink, and is Reference-shaped
A CLI tool is one of the universal test services, and `python-logging` told it that its stdout result is
not a log event without saying where the log events go — so nothing stopped a logger writing to stdout
from interleaving diagnostics with the data a caller pipes onward. Rule 1 now adds that a program
whose stdout is its product writes every log event to stderr, stated beside the stdout sentence in
`## The event` and backed by a hard stop; the description and both index lines state it as conditional
on such a program. Rule 3 no longer renders every event in one machine-readable format: the one
configuration picks the rendering for the sink — machine-readable wherever a collector reads it; on an
interactive terminal it may be human-readable — and routes a framework's and a driver's loggers
through it, with a new hard stop, addressed to an application's entry point, for a library's records
that bypass it. Rule 1 and its `print()` hard
stop now name one condition, "an entry-point debug path behind a flag", where rule 1 had said
"deliberate". Separately, the skill produces no file, so it is Reference-shaped: the `## Template —
structlog` heading is gone and its snippet, distributed-package comment included, is the example in
`## The event`, beside the interpolated-sentence counter-example; its lead-in names the library and
says that, unconfigured, it renders for a terminal on stdout, so the entry point sets both. A Reference
skill omits `## Other bindings` (`meta-skill-author`, *Skill shapes*), so its two stdlib bullets are
folded into one paragraph of `## Configuring the logger` that keeps who the binding is for (a
distributed package, and an application that chooses it), how fields reach the record, what it buys and
what it costs. With no template heading left to name a stack, the translate-and-stay-silent example's
lead-in names SQLAlchemy as one example, and `## Never log and re-raise the same event` is renamed
`## Logging a re-raised error` to name its subject; nothing cited the old heading. No rule was
renumbered, so the citations of rules 1 and 3 elsewhere stand.
**Reverse by:** restoring the `## Template — structlog (an application; …)` and `## Other bindings`
sections ahead of `## The event`, the `# yes` line in its example and its plain lead-in, the
`## Never log and re-raise the same event` heading without the SQLAlchemy lead-in, the "deliberate
entrypoint debug path" wording and the one-format clause of rule 3, and deleting the stderr sentences,
the rendering paragraph, the stdlib paragraph and the two new hard stops in `python-logging`; with its
description, both index lines and the `python-style` paragraph of `CLAUDE.md` restored to their
wording before this entry.

### D115 — `flat-test-integration-setup` points at `test-principles` instead of restating it
The skill restated what its own rules and `test-principles` already carry. Rule 4's pool and transaction
scopes are now the *Fixture scope rules* subsection's, cited, with only the one-connection consequence
kept. The `filterwarnings` hard stop points at reliability rule 9, which states the narrow `"ignore:…"`
entry and its reason. The prose after the pytest configuration shrinks to a pointer at rule 8, which
already explains the closed-loop crash, and the `truncate_all` paragraph keeps only the autouse
finalization order that rule 7 relies on without explaining. Rule 2 opens with its condition — where the
suite can reach a database it did not start — as rule 3 already did, since the template's `db_dsn`
yields only the suite's own container and has nothing to guard. The hard stop against relaxing the
guard for a local database duplicated the first guard stop, whose reason now ends that stop.
`## Other bindings` gains one sentence for a second, non-relational store: its own session-scoped
container and client, isolated by a per-test namespace deleted at teardown. No obligation changed.
**Reverse by:** restoring rule 2's unconditional opening, rule 4's two-sentence scope argument, the
local-database hard stop, the `filterwarnings` stop's `"ignore:..."` wording, the loop-scope paragraph
and the full `truncate_all` paragraph in `flat-test-integration-setup`, and removing its second-store
bullet under `## Other bindings`.

### D116 — A raise path expects the narrowest class and the field that distinguishes it
`test-principles`' *Assert strength* had five recipes and no word on the raise path, so the rule that a
test never expects a bare `Exception` lived only as family restatements: a hard stop in
`flat-test-persistence` and a clause in `hex-test-capability-adapter` rule 7. Recipe 6 now owns it for
any project: expect the narrowest class the contract raises, never `Exception` or any ancestor of that
class shared with unrelated failures — so a library whose contract raises `ValueError` still expects
`ValueError` — and assert the one attribute that distinguishes the failure from others of its
class — an error code, a context key, the offending input — or, where the class carries none, the part
of its message that does, so a library or CLI tool with no error catalogue still applies it. The
`flat-test-persistence` hard stop keeps only its family half (the driver's own class → expect the
translated catalogue class, rule 7); `hex-test-capability-adapter` rule 7 keeps the probe's SDK class
as the legitimate exception and cites recipe 6 for it; `hex-test-application-handler`'s list of the
universal recipes names the sixth. Three `pytest.raises(NotFoundError)` blocks in
`hex-test-repository-contract` asserted the class alone and now assert `context["id"]`, which the
repository templates already set. `hex-test-application-handler` rule 7 keeps only its fake-specific
half and points at recipe 6 for the rest; `hex-test-domain`'s unknown-enum-value test and rule 15, and
the first undo test in `hex-test-application-handler/FAKES.md`, expect their class with a `match=` on
the message, since for those classes the message is the only distinguishing part.
**Reverse by:** deleting recipe 6 and restoring "Five recipes" in `test-principles`, restoring
"expects a bare `Exception`, or the driver's own exception class → stop; name the catalogue exception
the translator produces, or the test pins nothing the package promises." in `flat-test-persistence`,
"never a bare `Exception`" in `hex-test-capability-adapter` rule 7, the five-item list in
`hex-test-application-handler` and the full text of its rule 7 ("pins the exception's machine-readable
context, not just its class. Capture the raised catalogue exception … and assert the `context` entries
that are the contract."), the class-only `NotFoundError` asserts in `hex-test-repository-contract`,
and the `match=`-free `pytest.raises(ValueError)` in `hex-test-domain` (template and rule 15) and
`pytest.raises(RuntimeError)` in the first undo test of `hex-test-application-handler/FAKES.md`.

### D117 — The flat entrypoint templates mark their optional blocks; a delivered record is timed by its sender
**The delivered record's stamp (`FooDelivery`, later `FooChangePayload`) reversed by D169.**
**`record_batch([foo])` reversed by D131.**
Shape 1's process definition in `flat-entrypoint` and the uvicorn process definition in its `HTTP.md`
built an engine and, in Shape 1, an HTTP client, followed by a sentence saying each block exists only
for a role the service has. An agent copies the template and not the sentence after it, so a queue
consumer that stores nothing got an engine. Shape 1 now marks every line that exists only with a
store or an upstream, imports included, so honouring the markers leaves valid code: `httpx` and the
`foo_api` import `# only with an upstream`, the `postgres` import `# only with a store`, the engine line
`# only with a store (so are try/finally, repository)`, the `api` line saying the run moves out of the
client block without one, and that block's line `# only with an upstream` — the way the family's trees
mark theirs. The sentence is gone. The uvicorn template carries no marker: its route and run function
exist only with a store, so the engine there is not optional. The longer comment wordings the review
proposed did not fit the catalogue's 120-column line length (`python-toolchain`).
Rule 9 said a redelivered request already recorded is answered as a success, which a route satisfies
while rewriting the row with a new timestamp; it now also changes nothing, agreeing with rule 15's
idempotency under redelivery, and the hard stop names both failures. The `HTTP.md` run function took
`observed_at` from the wall clock, so every redelivery rewrote the row. The stamp belongs to what a
sender delivers, not to the shared wire record a fetched upstream also returns — putting it on
`FooPayload` would have failed every poll's validation — so `HTTP.md` declares
`FooDelivery(FooPayload)` with `sent_at: AwareDatetime` in `schemas/`, the route validates it and
`record_foo` writes its `sent_at`, and a sentence states the split: a delivered record is timed by its
sender, a fetched one by the run. The prose after `record_foo` claims only that an exact redelivery
writes what the row holds, and leaves keeping the newer of two out-of-order deliveries to the conflict
clause (`flat-persistence`); Shape 3's consumer paragraph gains the same clock clause. In
`flat-test-run-function` the HTTP wrapper test posts `sent_at`, and the poll idempotence paragraph says
the second run "adds no row" rather than "changes nothing", since the run's own clock rewrites
`observed_at`; its rule 3 asks the second run to have added no row and changed nothing its input
determines, rather than an unchanged observable state. `FooDelivery` imports `FooPayload` from its
sibling module by one dot (`python-packaging`). `record_batch([foo])` stays; no single-row method was
added.
**Reverse by:** in `flat-entrypoint/SKILL.md`, removing the `# only with …` comments from Shape 1's
imports and body, restoring the paragraph "Each block here exists only for a role the service has: a
service with no store builds no engine, one with no upstream builds no transport." after it, dropping
"and changes nothing" from rule 9, restoring its hard stop to "…answered as a failure → stop (rule 9).",
and dropping ", the run writing values taken from the message, never the clock" from Shape 3; in
`HTTP.md`, restoring `FooPayload` in `web/app.py`'s `myapp.schemas` import and the route's parameter to
`payload: FooPayload` passed on as `payload`, "validates the body with the payload model", removing the
delivered-record paragraph, the `FooDelivery` template and the paragraph after `record_foo`, and
restoring `record_foo(repository, payload: FooPayload)` with `observed_at=datetime.now(UTC)` and its
`datetime` import; in `flat-test-run-function`, removing `sent_at` from the HTTP test's body, restoring
"changes nothing" in the idempotence paragraph and "run twice, assert the observable state is
unchanged" in rule 3.

### D118 — Smaller leftovers: a `context` key names the input, and the checker's dead placeholders go
`exception-catalog` states that a `context` key names the input, not the failure, and then showed
`{"field": "name", "constraint": "uq_foos_name"}` as its example — a key that names the constraint that
failed. The example is now `{"foo_name": foo.name}`, the spelling `python-logging` raises with. The
constraint name stays where it is a contract rather than an example: the relational adapter in
`hex-persistence` sets it and `hex-test-repository-contract` and `hex-test-application-handler` assert
on it. `tools/check_template_imports.py` listed `mycommon`, `store_sdk` and `shared` as placeholder
modules; no fenced `python` block imports any of them, and none is in the `CONVENTIONS.md` placeholder
table, so all three are dropped. The checker reports the same 231 resolved, 0 missing, 0 unchecked
before and after. The flat/hex difference in the test engine's pool pre-ping is closed with no change:
neither family states a rule about it, so there is nothing to align.
**Reverse by:** restoring the `{"field": "name", "constraint": "uq_foos_name"}` example in
`exception-catalog`'s `What context carries` and the three names in the checker's `PLACEHOLDERS`.

### D119 — In a module holding a class, its private helpers come after it
The maintainer's read-through found both orders in the templates, once in the same module
(`hex-persistence`'s repository put `_map_integrity_error` above the class and `_apply_filter` below it).
The maintainer chose *after*: a module reads from its interface down to its details — constants, then
the class, then the helpers it calls. `python-packaging` states it beside the rule that lets a module
hold one class and several private functions, and in its rule 3; the two repository templates move
their helpers below the class. The rule is scoped to a module holding a class, which is the question
asked: modules made only of functions — test modules, `__main__`, an app factory — keep their helpers
where they are, and 17 of them put helpers first; widening the rule to them is a separate decision.
**Reverse by:** deleting the sentence and the clause of rule 3 in `python-packaging`, and moving
`_translate` and `_map_integrity_error` back above their classes.

### D120 — `when_to_use` is optional, and neither its presence nor its absence is a defect
**That `description` must stand alone reversed by D164.** **The field itself reversed by D178.**
18 skills carry `when_to_use` and 30 do not, nearly all of `pyhouse-hex` among the latter. The
maintainer chose to legalize that state as it is rather than even it out: the field is Claude Code
only, every other client matches on `description` alone, so it is written where there are trigger
phrasings worth adding beyond what `description` already carries, and `description` must stand alone
either way. `meta-skill-author` now says so beside the field. No skill changes, and no sweep follows.
**Reverse by:** deleting that sentence, and then either adding the field to the 30 or removing it
from the 18.

### D121 — A template earns its place by being copied
**The keep of the forge settings block reversed by D130.**
The maintainer's read-through found `## Template(s)` filled where nothing is copied: `git-branching`
carried a fourteen-line script — switch, fixup, autosquash, force-with-lease push, open and merge the
request — that no repository takes as written, that rule 4 does not need, and that named its branch
`feat/…` where this repository's own flow says `feature/…`. `meta-skill-author` now says a template is a
file or block of text most projects would take as written, and anything else is prose beside the rule
or nothing. `git-branching` keeps the branching section a repository records and the forge settings
that enforce it, and the script becomes one sentence carrying the only fact it had that an agent may
not know (the git 2.44 `--autosquash` behaviour), keeping `GIT_SEQUENCE_EDITOR=:` in the fold command,
without which a non-interactive agent's `rebase -i` opens an editor and hangs. A skill left with
nothing to copy omits `## Template(s)`, as a reference or process skill does, and the required-sections
sentence points at that exception. `git-commit-message` keeps its format block: every
commit message is written from it. No other skill was swept against the new line; that is lens-1 work
for `/review-skills` as each skill comes up.
**Reverse by:** deleting the bullet in `meta-skill-author`'s universal rules and restoring the script
in `git-branching`.

### D122 — `flat-project-setup` lays the migration bootstrap with the tool's init and states what to change
Block B carried a full `env.py`, a full `script.py.mako` and a `0001_baseline.py`, and the body opened
with a directory tree. The tree restated `python-toolchain`'s src layout; where migrations go is rule 1's,
now worded to carry the location the tree showed. The two generated files are what `alembic init -t
async migrations/postgres`, run from the distribution root, already writes; what this family adds is
only the handful of changes, so block B now gives the command and the obligations on its output: nothing
in `alembic.ini` names a database, the environment builds its engine from the data-access component's
settings and disposes it however the run ends, `target_metadata` is the package's one metadata, every
table module is imported, and offline mode is refused. Checked against Alembic 1.20's async template:
its `env.py` builds the engine from the ini section, sets `target_metadata = None` (autogenerate then
refuses to run), disposes only after a clean run and carries an offline branch; its `script.py.mako`
annotates with `typing.Union`/`typing.Sequence` and orders `from alembic import op` before
`import sqlalchemy as sa`, which breaks `python-style` and the `I` selection — so the template's edits
are stated as a rule rather than the house forms being assumed. The baseline's obligations were already
rule 7 (now 8) and the hard stops; its code block is reduced to a sentence. Rules 5 and 6 absorb what the
templates carried (disposal, the metadata target), a new rule 7 states that the generated bootstrap is
changed before the first revision, and a hard stop names the unchanged-output failure; rule 7 and that
hard stop restate what the deleted templates enforced by being the file itself. One thing is not a
restatement: the generated `env.py` calls `fileConfig` on `alembic.ini`, whose logging sections — `[loggers]`,
`[handlers]`, `[formatters]` and the `[logger_*]`, `[handler_*]`, `[formatter_*]` sections they list — give Alembic's records their own handler and format beside the service's
structured stream — `python-logging` rule 3 and its hard stop on a library's records bypassing the
configured logger. The deleted `env.py` configured no logging at all, so the skill said nothing either
way; block B now has the environment configure logging as the service's other process definitions do,
deletes the ini's logging sections with it, and names `fileConfig` in the hard stop. The same pass
states that `init`'s `README` is deleted, that the tool's explanatory comments go (`python-style`,
Comments), and spells the import-order edit as `import sqlalchemy as sa` ahead of `from alembic import
op`; `flat-layered`'s pointer for the tree beside `src/` moves from this skill to `python-toolchain`
rule 1.
**Reverse by:** restoring the directory tree after the opening paragraph, the `alembic.ini`, `env.py`,
`script.py.mako` and `0001_baseline.py` blocks in block B with the prose between them, rules 1, 5 and 6
to their earlier wording, dropping rule 7 and renumbering 8 back to 7, dropping the unchanged-output hard
stop, the logging bullet and the logging clause of the `alembic.ini` paragraph, and restoring the
description's parenthesis "(`alembic.ini`, the environment under `migrations/postgres/` that reads the
connection string at its own composition root, the revision template, and a baseline only over a schema
that already exists)".

### D123 — Fifteen skills' production templates drop the comments `python-style` does not sanction
An agent copies a template verbatim, so every comment and docstring in one lands in every project, and
`python-style` allows a comment only as a single short line of non-obvious *why*. The production
templates carried more. `hex-wiring`'s `CONTAINER.md` had a docstring on each provider class and on
`create_container`, a two-line note on where the repository binding is merged from and a per-line
`# one line per handler`; all are gone and their content is a paragraph before the block. In
`hex-restapi-app`, `main.py`'s middleware placeholder comment and its commented-out router include
are gone — the notes under the block say where a middleware and a router are added — and so is the
comment above `MIDDLEWARE_ERRORS`, which the prose after the block already states. In
`hex-restapi-auth`, the field comment on `CurrentUser.id` (restated by the prose below it), the
"protocol is NOT imported" import comment (now named in the paragraph that points at
`hex-capability-adapter`) and `_RoleDependency`'s docstring (now the sentence introducing the gate)
are gone. `hex-application`'s `# <file>.py` headers in its two-file query blocks became a line of
prose naming the files, as its other two-file sections already do without them. `python-logging`'s
note that a distributed package uses the stdlib logger moved into the sentence before its example.
`hex-capability-adapter`'s "protocol is NOT imported" import comment is gone; its rule 2 and its import
rules already state it. The file-path header comment opening a block became a line of prose naming the
file before it in `hex-patterns` (both unit-of-work blocks), `hex-persistence`'s `TABLE.md` (two) and
`REVISION.md`, `hex-project-setup` (`alembic.ini` and `env.py`, whose "async, online mode only" reason
moved into that line), `exception-catalog`, `python-versioning` and `python-workspace`.
`python-packaging`'s `# imports` elision marker, a structural label `python-style` bans by name, became
a real import the block uses (`from dataclasses import dataclass` on the class), so the order imports →
`__all__` → definitions reads the same. In `hex-restapi-endpoint`'s `TRANSFER.md` the "beside
`router = APIRouter(...)`" comment moved into the prose before the upload block and the `media_type`
annotation is gone; `hex-restapi-schema`'s paging comment on `FooListResponse` is gone, rule 7 stating
it; `hex-persistence`'s `REPOSITORY.md` comment on `_SORT_COLUMNS` moved into the prose before its
block. With `main.py` no longer carrying a router include, `hex-restapi-endpoint` states where the
include goes — between `register_error_handlers(app)` and `setup_dishka(...)`.
Kept, and why: the two one-line *why* comments in `hex-restapi-app`'s `schemas/errors.py` (the bare
number for an unknown status; the annotation that strict mypy needs at the decorator), which are true
in the reader's file; every optional-line marker (`# only with …`, `# only where …`), including
`flat-entrypoint`'s extended ones, because D117 put that instruction in the template precisely because
an agent does not copy the sentence after it, and because `python-style`'s `## Comments` now says such a
marker is addressed to whoever copies the template and never lands in the project's file; the
`env.py` unused-import suppression and its reason, which `hex-project-setup` sanctions; and the
`# yes` / `# no` contrast labels and per-line annotations in `python-packaging` and `python-logging`,
which are illustrations of a rule rather than files a project copies. Test skills are not covered by
this change, and production templates outside the fifteen skills named here were not swept.
**Reverse by:** restoring the docstrings on `SettingsProvider`, `InfrastructureProvider`,
`FoosProvider` and `create_container`, the repository-binding comment and the per-handler comment in
`CONTAINER.md`, and dropping the paragraph before its block; restoring the middleware comment and the
commented-out router include in `hex-restapi-app`'s `main.py`, its "router-include block is a
placeholder" note, the shorter "No other middleware is presumed" note and "`main.py` leaves a
placeholder where they are wired in", and the comment above `MIDDLEWARE_ERRORS`; restoring the
`CurrentUser.id` field comment, the import comment and the `_RoleDependency` docstring in
`hex-restapi-auth` and dropping the prose that replaced them; restoring the `# <file>.py` headers in
`hex-application`; moving the distributed-package note in `python-logging` back into its example;
restoring the import comment in `hex-capability-adapter`, the file-path header comments (and
`hex-project-setup`'s reason on `env.py`'s) in place of the prose lines naming those files, the
`# imports` marker in `python-packaging`, the `TRANSFER.md`, `hex-restapi-schema` and `REPOSITORY.md`
comments, and `hex-restapi-endpoint`'s shorter router-registration sentence; and dropping the
optional-marker paragraph from `python-style`'s `## Comments`.

### D124 — A hard stop is a test, not a limit
`meta-skill-author` bounded the body at ~500 lines and nothing else, and hard stops had grown into a
second copy of the rules: a skill's `## Hard stops` restated its `## Rules` with "→ stop" appended, so
one obligation was written twice and paid for twice on every load. A count was weighed and rejected —
it would be met by merging unrelated rules or dropping real ones, the same defect a bullet cap on
`## When to use vs. neighbours` was. The skill now states a test instead. Rule 7 says a hard stop
exists only for a wrong turn no rule in this skill governs — an action taken before any rule
applies: the request itself, the choice of skill, whether to write at all — stated as that action,
and every plausible wrong-skill case is one, with a redirect. The remedy decides which a stop is,
not its phrasing: one whose remedy is another skill, or writing nothing, stays, and one whose remedy
writes something in this skill differently goes however it is worded — declining and writing it
otherwise here counts as the latter — its better wording moving into the rule first. A stop can
always be reworded as an action, so the phrasing alone decides nothing. An intermediate reading
kept a content stop wherever it named a concrete action an agent is about to take; the maintainer
chose the narrower criterion over it, because such a stop still guards what a rule already governs and
is paid for twice. The portability gate's intro gains the remedy one deleted stop carried: whatever a
question flags is replaced with a placeholder or deleted before the skill ships. The canonical template's `## Rules`
placeholder says a rule states one obligation once, that there is no numeric limit, and that past ~20
entries review checks for two concerns to split or move to a sibling file; its `## Hard stops`
placeholder points at rule 7. `QUESTIONS.md` gains lens 4 question 7. It sits in lens 4, not lens 3,
because it is answered by reading the skill against `meta-skill-author`, with no test service and no
generation: a stop that restates a rule changes nothing an agent builds, so lens 3 would not see it;
what it costs is context, which is a contract matter. `meta-skill-author` applied the test to itself:
of its 17 hard stops, the 14 that restated one of its own sections or rules (the `description` and
`when_to_use` ones, the length limits, a library-free rule, a second template, the neighbour count,
publishing with Claude Code-only keys, application names, template comments, the vendor manual,
unchecked imports, evidence language, the portability gate and unmarked skeleton lines) are gone, and
the two that name an action taken before any rule applies stay — asked for a skill an existing one
covers, and writing one from material nothing survives. The last was reworded as the action. A third,
asked for a skill built on another frontmatter field, had a remedy that writes it differently here,
so it moved into `## Frontmatter` as "No other field; information that would need one goes in the
body." The four shapes' descriptions and examples moved to `## Skill shapes` in the sibling
`CONVENTIONS.md`, the picking table staying with a pointer, which with the stops brings `SKILL.md`
from 510 lines to 457. The sweep of every other skill against the
test is a separate change, backlog item 16.
**Reverse by:** restoring rule 7 as "**Hard stops are explicit.** Every plausible wrong-skill case
becomes a hard stop with a redirect. This is how a reader recovers from misclassification without
overreaching." followed by its unchanged last sentence; dropping the added sentences from the
`## Rules` and `## Hard stops` placeholders and from the portability gate's intro; restoring the 14
deleted hard stops and the frontmatter-field stop, dropping its sentence from `## Frontmatter`, and restoring the earlier wording of the question-5 stop; moving the four `###` shape sections back from `CONVENTIONS.md` into
`## Skill shapes` before `### Picking a shape`, with "(rule 1)" and "this skill" in place of their
qualified forms, and dropping the pointer and the "four skill shapes" mentions in both files' openings;
and dropping lens 4 question 7 from `QUESTIONS.md`, with question 2 again asking that "each plausible
wrong turn has a hard stop".

### D125 — Placeholders stay `Foo`/`Bar`; no template syntax
Jinja-style placeholders (`{{ aggregate }}` rather than `FooRepository`) were proposed and are
rejected. A template must stay valid Python: `tools/check_template_imports.py` parses every fenced
`python` block, and braces would make every block a syntax error, which that script skips silently —
it returns no imports for a block that does not parse — so no template's imports would be verified
again. An agent copies a template verbatim and
could leave the braces in the reader's file. And a slot still needs its names derived —
`{{ Aggregate }}Repository`, the plural, the snake case — which is `naming`'s job and what `Foo`,
`foos` and `IFooRepository` already show worked through. What the proposal rightly noticed is that some
templates read as an invented domain (`BarGateway`, `BarToken`); that is one template carrying one
application's shape, a lens-1 defect fixed in that template (backlog item 19), not a matter of syntax.
**Reverse by:** choosing a slot syntax that still parses as Python, rewriting every template and the
`CONVENTIONS.md` placeholder table to it, teaching `tools/check_template_imports.py` to read it, and
stating in `naming` how each derived name is spelled from a slot.

### D126 — `hex-patterns` is dissolved: the unit of work joins `hex-persistence`, compensation `hex-application`
Taken by the maintainer (backlog item 23). The skill held two patterns that share nothing but spanning
layers, and neither is a catalogue of patterns; each now sits beside the artifact it depends on.
The unit of work went to `hex-persistence` as a sibling topic file, `UNIT_OF_WORK.md`, next to
`REPOSITORY.md`'s unit-of-work-managed form it constructs: the domain protocol, the SQLAlchemy
implementation with its three load-bearing details, its dishka binding, and the handler form that
opens it. The handler form stayed with the protocol rather than going to `hex-application` because a
unit of work is never written without its protocol and implementation, so an agent writing a handler
that writes two repositories has to open that file anyway; `hex-application` fires on the handler and
routes there in its Command or query bullet, command handler rule 7, `When to use` and a hard stop, and
splitting the handler off would have made two reads and put the handler-side rules (commit last,
nothing caught inside, no retry) away from the exit-rolls-back behaviour they rely on. Its eight rules
became `hex-persistence` rules 15–17 (one per scope and never per aggregate, with the naming section
reduced to a sentence; one per `execute` from a factory, the binding rule pointing at `hex-wiring`,
which already owned it; commit last, no catch, no retry) and a sentence added to rule 7 (a joining
repository is handed the open handle, never a factory). Compensation went to `hex-application`: its
seven rules became a `Compensation` subsection of Rules (rule 1, the only sanctioned `try/except`, was
already command handler rule 5(a) and merged there; the when-to-use bullets, the several-side-effects
and success-path-cleanup paragraphs became rules 1, 6 and 8), and its template — `hex-application`'s
own `CreateFooHandler` with the undo — went to a sibling `COMPENSATION.md`, because in the body it would
have taken `SKILL.md` past ~500 lines for a form most hex services do not have. Dropped: the "both
patterns together" template (a sentence in each file says compensation's `try` wraps the `async with`),
the separate `CreateFooCommand` block (a sentence says the one command gains `data: bytes`), the
structured-logger bullet under Other bindings (`hex-application` already has one), the neighbour line
on CLIs and workers, and the hard stops a rule already catches — one repository only, per-aggregate
naming, a settable protocol member, a mismatched `__aexit__`, an unguarded undo, and an undo's failure
stopped anywhere but the handler's guard (its remedy is how to write the undo, now the end of
Compensation rule 4). Kept as hard stops, because a rule does not route them: no reversing method on
the port, a saga, and a unit of work spanning two backends. `paths` gained
`**/domain/uow/**` on `hex-persistence`; `hex-application`'s stays `**/application/**`.
**Reverse by:** recreating `plugins/pyhouse-hex/skills/hex-patterns/SKILL.md` from the commit before
this one, deleting `hex-persistence/UNIT_OF_WORK.md`, `hex-application/COMPENSATION.md`,
`hex-persistence` rules 15–17, the rule-7 sentence and its two-backends hard stop, `hex-application`'s
Compensation subsection and its two compensation hard stops, restoring both descriptions and the
`hex-persistence` `paths`, repointing every reference named in this commit back to `hex-patterns`, and
restoring the counts (48 skills, 24 hex, Hex core 12).

### D127 — Every skill swept against the hard-stop test: a stop survives only where its remedy writes nothing here
Taken by the maintainer (backlog item 16). `meta-skill-author` rule 7 decides a hard stop by its
remedy: one that sends the work to another skill, or writes nothing, stays; one whose remedy writes
something in this skill differently is a rule, and its better wording moves into that rule before the
stop is deleted. Every skill in all four plugins was swept against it. Bullets under `## Hard stops`
went from 182 to 54 in `pyhouse-universal`, 18 to 6 in `pyhouse-git`, 213 to 82 in `pyhouse-hex` and
117 to 20 in `pyhouse-flat` — 530 to 162. Nothing a deleted stop said was dropped unless a rule already
said it; the rest was folded into the rule it restated, and a stop whose obligation no rule stated
became one (`flat-layered` rule 15, `flat-entrypoint` rule 16). The review of the sweep narrowed both
to the stop they replaced — business logic, not wiring, logging or the loop around a run; a process
that waits, not a consumer that never does — restored the `hex-test-domain` stop that writes no file
for a value object with no invariant and no custom equality, and kept three `python-versioning` limits
unconditional (no bump for elapsed time or effort, no break shipped as a smaller segment, no fix as a
post-release, with rule 15's release note) rather than lifted with rules 6 and 8 by the precondition
table. `pyhouse-reviewer` Step 3 now judges a stop by the same test, keeping that a rule's exception
holds wherever the rule is applied, and `CLAUDE.md`'s sentence on the engine rules no longer promises
a matching subsection of `## Hard stops`.
Rules merged or emptied by the sweep renumbered their neighbours: `flat-layered` (3 and 5 merged, 13
removed: 6–12 → 5–11, 14–16 → 12–14, 15 new), `test-principles` reliability rules 4–9 → 3–8,
`architecture-choice` 9 → 8, `hex-test-repository-contract` 20 → 19 and 22 → 20, `hex-test-restapi-auth`
18–24 → 17–23; every live citation was updated to the new numbers. Citations in earlier entries of this
file keep the old numbers on purpose: each records the skill as it stood when that decision was taken.
**Reverse by:** restoring each skill's `## Hard stops` from the commit before the sweep's first commit,
reversing the renumberings above and every citation updated for them, removing `flat-layered` rule 15
and `flat-entrypoint` rule 16, restoring `pyhouse-reviewer` Step 3's "a hard stop is its rule's trigger"
paragraph and the `CLAUDE.md` sentence — and, unless rule 7 is reversed with it, the next review will
find every restored stop a restated rule.

### D128 — Five read-through items closed: the row mapper, hex's migration bootstrap, template comments, a fake unit of work, `domain/uow/`
Taken by the maintainer (backlog items 28–30, 32 and 33). **28:** `python-packaging` owns helper
placement and wins — a helper that reads no `self` is a private module function after the class.
`hex-persistence` rule 11 and `REPOSITORY.md` rule 23 no longer make a single-use helper a private
method, and `_row_to_entity` is a module function after `FooRepository`, shared with the session form.
**29:** `hex-project-setup` block B now states what `flat-project-setup` does: `script.py.mako` takes
the house annotation forms, `import sqlalchemy as sa` ahead of `from alembic import op`, and loses the
tool's comments; `env.py` disposes the engine in a `finally`, refuses offline mode and configures
logging through `myapp.logging.configure_logging`, the service's one logging setup, written once where
the service has none and called by every entrypoint (`python-logging` rule 3); rule 6 states the three.
**30:** the template comments `python-style` does not sanction are gone — the check-constraint suffix
note in `hex-persistence/REVISION.md`, the read/mutation labels in `hex-restapi-auth/ROUTES.md`, the
`409` notes in `hex-restapi-endpoint`, the SQLSTATE gloss in `flat-persistence/REPOSITORY.md` and the
explanation after `hex-project-setup`'s `noqa` (no suppression requires a reason) — each instruction
moved into prose; the `cast` reason in `hex-persistence/REPOSITORY.md` and the invariant note in
`hex-restapi-schema` are a single short *why* each and stay. **32:** `hex-test-application-handler`
Fakes rule 10 obliges a fake unit of work that hands out the fake repositories, records its commit and
exposes writes outside it only on commit, while reads inside it see its own writes, with the test pinning that and that an exception commits nothing — a
rule, not a template, since most handlers take no unit of work. **33:** `hex-conventions`' derivation
table gains the unit-of-work protocol's row, `domain/uow/i_unit_of_work.py`, as `UNIT_OF_WORK.md`
places it.
**Reverse by:** restoring the private-method wording in `hex-persistence` rule 11 and `REPOSITORY.md`
rule 23 with `_row_to_entity(self, …)` inside the class (and then reconciling `python-packaging`,
which would lose); restoring block B's generated-as-is revision template, the unguarded dispose and the
env.py with no offline check or logging call, and deleting `hex-project-setup` rule 6; putting the
removed comments back in the templates; deleting Fakes rule 10; deleting the `hex-conventions` row.

### D129 — No "run function", no `guarded`, and a minimal HTTP trigger
Taken by the maintainer (backlog items 12 and 13). **12:** "run function" was the body of a durable
engine's unit of work, kept after the engine left (D50), and is no industry term; no skill names it as a
concept any more. The obligation stays in `flat-entrypoint` rules 2 and 3 without the term — the work a
trigger performs is a plain framework-free function in a module named for its work, taking every
dependency as a parameter and named by `naming` for what it does, and every trigger calls it. The skill
`flat-test-run-function` keeps its name for now. `guarded` shared the root: the `containment.py`
template, the loop's `guarded(...)` call and the requirement that containment be one named function,
defined once and returning a value a test asserts on, are gone. Rule 8 keeps the behaviour — a process
that outlives one run keeps running when one fails, the failure logged once; a process that does one
run and exits contains nothing; a broker-delivered unit whose run failed is returned (rule 15) — and
the reason stays with it: the catch wraps one run in a function of the process definition that takes
what it needs as parameters (`sync_foos` in the template, named by `naming`, in no shared module and
returning nothing), so a test reaches one run without driving the loop. `flat-test-run-function` rule 8
calls that function with the transport failing, then again, and asserts the second run's effect —
never the log line, never an escape built into the loop. Durable obligation 8's helper is "the progress
helper", so one word no longer names two things. `flat-entrypoint`'s own templates no longer import a
logging library; `HTTP.md`'s app module, which must run as copied, binds its logger in the one form
`python-logging`'s example shows, and its heading names that library. **13:** `HTTP.md` keeps only rule 9's wrapper — the factory, one rendering place,
one route, the server's process definition; the delivery record is a sentence, and `hex-restapi-app`
is named only as an example of a fuller shell.
**Reverse by:** restoring `containment.py`, the `guarded` loop fragment and the named-function wording
of `flat-entrypoint` rule 8, the containment template and the old rule 8 of `flat-test-run-function`,
and the "run function" definition in `flat-layered`, from the parent of the commits that added this
entry; restoring `HTTP.md` and the structlog lines from the same parent.

### D130 — A command block run once stays; a routine is a sentence; `git-branching` binds no forge
Taken by the maintainer (backlog item 31), with a later decision on `git-branching`. `meta-skill-author`'s
"earns its place by being copied" bullet now states the criterion D121 left implicit: a command block is
a template only when a project runs it once, as written — a bootstrap such as `flat-project-setup`'s
`alembic init`; commands repeated per change or per release become a sentence beside the rule, given
inline and whole, with any flag that keeps them from prompting. By it, `flat-persistence/SETUP.md`'s
`alembic revision --autogenerate` / `alembic upgrade head` block and `python-versioning`'s tag block
became sentences — the tag keeps its `-m`, since `git tag -a` without one opens an editor — and the
pre-release ladder went inline. The shapes paragraph no longer says shapes "add and remove nothing": a
shape adds no canonical section, and `CONVENTIONS.md` points at the table instead of restating it.
**D121's keep of the `gh api` block is reversed.** The team works on GitLab as well as GitHub, most
members have no `gh` CLI, and the skill says it assumes no forge. The block is gone, the heading drops
"on GitHub", the recorded block says "request" and the lead-in tells the repository to write its own
default branch and its forge's word for it, and one sentence names the three settings the forge enforces
once (rule 2): merge commits only, the branch deleted when it lands (rule 6), and `main` protected — no
push straight to it and no request merged until its checks pass, which on GitLab is a separate setting.
The fold command became `git -c sequence.editor=:`, which runs in any shell, and the recorded merge line
says each commit is cleaned up before it lands. The review also changed: `install-commit-hook` warns
that the shared install silences hooks a manager such as pre-commit wrote into the clone;
`python-versioning`'s template shows `0.1.0` with no `requires-python` (the floor is `python-style`'s),
its `version.py` exists only where a program reports its version, and rule 5 keeps an existing tag
series' spelling; `SETUP.md` drops what `flat-project-setup` and its own rules 16 and 20 already state,
says a revision is reviewed against rule 16 and drafted against a database only its author uses; and
`flat-project-setup` no longer pins `--rev-id 0001`.
**Reverse by:** from the parent of the commits that added this entry, restoring the `alembic revision` /
`alembic upgrade` block in `SETUP.md`, the tag block, ladder, `requires-python` and `1.4.0` in
`python-versioning`, the "sequence of commands" bullet and the shapes sentence in `meta-skill-author` and
`CONVENTIONS.md`, and `git-branching`'s `gh api` block, "on GitHub" heading and "pull request" wording.

### D131 — An older write never overwrites a newer one; a redelivery is rule 3's case; a delivery is one row
**`HTTP.md`'s `changed_at` field and its ordering pointer reversed by D169.**
Taken by the maintainer (backlog item 11, and a review finding that reverses D117's last sentence). No
new test: `flat-test-run-function` rule 3 already pins the second run of any run that can repeat. It now
names a delivery the sender may repeat — a webhook redelivery, an at-least-once broker delivery — says
the work's own test file pins it, never the wrapper's (rule 5), and that with no store the second run
sent what the first sent (rule 4); its idempotence template compares the values the input determines
rather than a count. `flat-persistence` rule 12 gains one conditional sentence: where an older write can
arrive after a newer one for the same key, the update is guarded by the row's ordering stamp — a version
or an instant fixed when the change was made or observed, the same on every delivery of it, never the
time of a delivery attempt or of the write — so an input stamped older never replaces a newer one, in the
row or in a batch collapsed by key. The stamp is defined by being fixed with the change, not by who
assigns it: a sender that restamps each attempt defeats a guard on its stamp, and a crawler whose runs
overlap has only the instant it fetched. An equal stamp may replace, so the copied update-set test still
passes. Rule 18 keeps the newest by that stamp in the in-batch collapse wherever the stamp guards the
write, and in a merge-time engine chosen once in the schema, so the guard does not lapse with rule 12 on
a store that deduplicates at merge time. `HTTP.md`'s delivery field is `changed_at` (was `sent_at`), its
pointer says keeping the newer is the data-access package's job (rules 12 and 18), and **the work calls
`repository.record(foo)`, the single-row form `REPOSITORY.md` describes — reversing D117's
"`record_batch([foo])` stays"**, so a webhook receiver no longer copies the batch machinery.
`flat-entrypoint` rule 10 and Shape 3 point at the same rules instead of naming a store mechanism. No
template gains a line for the guard; a test pinning it is left to item 26.
**Reverse by:** from the parent of the commits that added this entry, restoring `flat-persistence` rules
12 and 18, its precondition row and other-engine bullet; `flat-test-run-function` rule 3, its idempotence
template and paragraph and its wrapper test body; `flat-entrypoint` rule 10 and Shape 3; and `HTTP.md`'s
work paragraph, template (`sent_at`, `record_batch([foo])`) and pointer.

### D132 — The capability adapter templates one neutral call, with one client per integration
Taken by the maintainer (backlog item 19). `hex-capability-adapter`'s HTTP gateway was one application's
token client — `HttpBarGateway.fetch_token(subject) -> BarToken` behind `ICanFetchBarToken` — so every
service that copied it carried a subject, an expiry and a token type it did not have. The template is now
`HttpFooClassifier.classify(foo) -> FooKind` behind `ICanClassifyFoos`: an injected client and settings,
a request built from `Foo`, the body mapped into the existing `FooKind` inside its own translated scope,
and the status mapped as `exception-catalog`'s fallback example does. What only some services have is
shown as marked lines rather than removed — the credential (the secret field, its one unwrap in the
constructor, the header, the test's assertion of it) and the `400` row that becomes `ValidationError` —
each marker on its own line above a block, so honouring every marker leaves code that parses, type-checks
and passes the house lint. The review added obligations: each integration's factory builds its own
client, so a second upstream never inherits the first one's timeout (rule 5, `hex-wiring`'s
`CONTAINER.md`); settings sit one class per configured component, owned by `hex-conventions` block A; a
secret never rides in a URL the client library logs (rule 7); the upstream's labels are mapped onto the
domain's values, and whatever the conversion raises is the upstream's fault (rules 8–9). It reduced
others: rule 8 and most of rule 10 restated `exception-catalog` and are a pointer (rules renumbered
9–14 → 8–13); the error arms no longer put the exception's class name in `context` (`exception-catalog`
rule 11); the undo rule narrowed to a capability whose write a handler compensates. The test skill tests
the same arms plus the fallback row, with settings as a module constant and file names mirroring the
adapter's module. `hex-conventions` no longer uses a token manager as its adapter example.
**Reverse by:** restoring `hex-capability-adapter`, `hex-test-capability-adapter`, `hex-domain-ports`,
`hex-wiring` (`SKILL.md`, `CONTAINER.md`), `hex-conventions` and `hex-test-application-handler/FAKES.md`
from the parent of the first commit that added this entry; the shared-client binding then returns with
its single-timeout defect.

### D133 — Every hex template that logs does so once, configured, with its binding named
Taken by the maintainer (backlog item 34), widened by its review. The hex templates keep the structured
logger: unlike `flat-entrypoint` before D129, each hex log line carries an obligation — `hex-application`
Command handler rule 6, the warning a failed undo earns under compensation, and the central error
handler logging a failure once. What changed is that each line now logs once, under one configuration,
with its binding named. **Named:** `hex-restapi-app`'s template heading adds structlog;
`hex-persistence/UNIT_OF_WORK.md`'s handler heading names it and its lead sends another facade to
`hex-application`'s `## Other bindings`; its implementation heading names dishka. `hex-restapi-app` gets
no logging bullet of its own — `python-logging`'s *Configuring the logger* already covers the
alternative (lens 2 over lenses 3 and 4). **Once:** the shell's handler for bare `Exception` ran in
Starlette's outermost layer, which re-raises to the server, so one crash logged twice under uvicorn. It
is replaced by `UnexpectedErrorMiddleware`, a raw-ASGI class in `error_handler.py`, added first so every
declared middleware wraps it (the 500 keeps CORS headers and the event keeps a request id bound outside
it); after the response has started it re-raises unlogged, leaving the server one traceback. Every
`ErrorResponse` renders with `model_dump(mode="json")` — a UUID in a catalogue error's context had turned
an advertised 404 into a 500 logged twice — and the domain handler logs the rendered body's `context`,
so the log field is the string the body carries. **Configured:** `create_app` calls
`configure_logging()` first; the note names `uvicorn --factory` (never a module-level `app`), so the
setup runs after the server configured its loggers and takes them over. `python-logging` rule 3 now
requires the setup to be safe to run again — one handler of its own, none it did not install removed —
because each test builds the app again. `hex-project-setup` states the setup and that every entrypoint
calls it in block A and rule 1, not only in the migration block. `hex-architecture` says the
entrypoint's catch-all logs a non-catalogue failure without handing it back to the framework.
**Reverse by:** restoring `_handle_unexpected` as an `@app.exception_handler(Exception)`, dropping
`UnexpectedErrorMiddleware` and its `main.py` line, note and rule 6 clause; removing `configure_logging()`
from `create_app` and rule 3's added sentence, and moving the setup sentence back into
`hex-project-setup` block B and rule 6; reverting `model_dump(mode="json")` and the logged `context`; and
restoring the headings, the `UNIT_OF_WORK.md` lead, the replaced paragraphs and the indexes' "no
middleware", from the parent of the commits that added this entry.

### D134 — A universal `persistence` skill owns every store-generic data-access obligation
**That the chunked multi-row write stays in flat, and batched writes out of `persistence`, reversed
by D142.**
Taken by the maintainer on 2026-09-28 (backlog items 14 and 21, "all store-generic"), revised by a
four-lens review and a re-verification. One universal reference skill, `persistence`, holds what every
program with a store obeys whatever its family: one transaction owner per callable and none across two
stores; driver errors translated at the data-access edge on every public method, by one translator
shared from the second class onwards, with the field and the full constraint name in the context;
constraint names from one convention, matched whole; a pure row mapping; instants stored unambiguously;
the stored shape decided by meaning, a closed set or a length limit being the program's rule and not a
stored type; indexes on what is filtered, joined and sorted; a table name derived by one rule; no schema
created as a side effect of reading or writing; explicit conflict resolution where a write resolves one;
an older write never replacing a newer one (a conditional write, else a single writer per key);
deduplication by the store; a total order on every paged read; migrations run once, before the new code
touches the store, with expand-then-contract only where two releases run at once; reversible revisions;
no logging. A precondition table says which rules lapse for a store without transactions, named
constraints a driver reports, a conditional write, a schema of its own, migrations, or two releases at
once. Both families had stated parts of this apart and were drifting — flat and hex set the shared
translator at the second and third class, and hex's "defaulted database-side" timestamps contradicted the
ordering stamp. Each family now keeps only its shape and binding and tells the agent to load
`persistence` before writing a file: flat keeps one package per store, the chunked multi-row write,
read-back, time-ordered keys, the settings and engine factory, retry as its cross-store choice and
migration placement; hex keeps the structural adapter and its two forms, the port's read contract, the
paired revision and the unit of work. The id policy stays in the families. The rule that `context` never
carries a library's class name holds for any translation, so it went to `exception-catalog` rule 11. The
review also made the hex templates translate every driver error on every public method, the pool's own
timeout and the unit of work's commit included (a refusal at commit is a conflict, not unavailability),
gave offset pages an id tiebreaker, and spelled flat's ordering guard in prose beside the upsert. Item 21
closes here: the flat family needs no conventions skill, and the one derivation it lacked, the table
name, is `persistence` rule 13. Declined: moving batched writes to `persistence` (the decision keeps them
in flat) and a template line for the ordering guard (item 11's decision, D131).
**Reverse by:** from the parent of the commits that added this entry, deleting
`plugins/pyhouse-universal/skills/persistence/`; restoring `flat-persistence` rules 1–21 and its
precondition table, `hex-persistence` rules 1–18, its Evolution section and topic files,
`exception-catalog` rule 11 and its two routes, `hex-store-repository` rules 7, 13–15, and the citations
in `flat-entrypoint`, `HTTP.md`, `flat-layered`, `flat-test-integration-setup`, `flat-test-persistence`,
`hex-project-setup` and `hex-conventions`; and restoring the index entries, counts, ownership row,
`plugin.json` description and `pyhouse-reviewer` pointer.

### D135 — The hex REST skills keep what most HTTP services share; a status is the boundary's; the auth probe assumes protection
**The endpoint test's one test per advertised code reversed by D238.**
Taken by the maintainer (backlog item 24, absorbing item 5) after a four-lens audit, a four-lens
verification and a re-verification. Four contested calls, each decided by the maintainer:
**`http_status` leaves the catalogue** — `exception-catalog` carries `code` and `context` and no
transport's outcome (rule 6); each transport maps a class to its outcome at its own boundary through the
class's ancestry (rule 13), as `hex-restapi-app`'s `STATUS_BY_ERROR`/`status_for` and
`flat-entrypoint/HTTP.md`'s own map do, and `hex-architecture` names the outcome in general (a status, an
exit code, a retry or a dead-letter), so a second transport adds a map rather than a field on every
class. **`TRANSFER.md` is deleted** — it was one application's CSV import/export pair with a reasonless
10 MiB ceiling and a bounded read that bounded nothing; its obligations are `hex-restapi-endpoint` rules
19–22, and no `ImportFoosHandler`/`ExportFoosHandler` exists anywhere. **The size-cap middleware template
is deleted**; one sentence keeps `MaxRequestSizeMiddleware(app, max_bytes)`, the name
`hex-test-app-invariants` finds it by. **The auth probe treats every operation as protected and public
ones as declared**, reversing former rule 15 (now rule 12) of `hex-test-restapi-auth`; the probe file's
public set is the one sanctioned table, and every probed operation must also refuse a token signed under
a key the app never issued (rule 15). Also taken: the shell translates an unknown path into the
catalogue's `NotFoundError`, a 405 stays in the framework's shape and 500 is never advertised; CORS is
added last of the declared middleware; the verifier requires `exp`, a 401's `reason` is a stable value
and never a library class name, and the `pyjwt>=2.10` floor is stated with the verifier, not in the
substrate; the conditional 409 is marked in-line; a PATCH field a client may clear passes its presence;
endpoint tests assert the body by value with one test per advertised code (endpoint-test rule 2
reversed); an adapter test counts checks, not raise sites (`hex-test-capability-adapter` rule 21); the
auth suite is authenticate-only with the rank form in sentences; flat `_render` JSON-encodes `context`;
`paths` is off the four REST skills; restatements across the family are deleted and the rules
renumbered. Declined here and proposed in the backlog (item 36): an obligation that the settings a
verifier needs fail before the app reports ready.
**Reverse by:** from the parent of these commits, restoring `exception-catalog` rules 6 and 13, its
*Optional* block and intro; `exc.http_status` in the handlers and `HTTP.md`, and `_describe`;
`TRANSFER.md`, the size-cap template, `_handle_unrouted`'s absence, old rule 15 of
`hex-test-restapi-auth` and old rule 21 of `hex-test-capability-adapter`; the numbering of
`hex-restapi-auth`, `hex-restapi-endpoint`, `hex-restapi-schema`, `hex-test-restapi-auth` and
`hex-test-restapi-endpoint`; and the index lines.

### D136 — The test obligations any store or HTTP test carries are `test-principles`'s; the flat test skills keep their binding
**The template's batch collapse superseded by D142.**
Taken under backlog item 26 (batch 1: the four `flat-test-*` skills), after a four-lens audit, a
four-lens verification and a check of the merged tree. What any project's store or HTTP test obliges
lived in both families, worded apart; it now lives once in `test-principles`: a *Datastore contract*
(the store is read back — by the test's own query or the subject's own read under test — never through
the write's return; a constraint name the translator branches on is pinned; the plain write and, where
the code has one, the conflict or update path are both tested; a forced driver error on each kind of
call asserts the catalogue class; the subject arranges its own rows; an older write after a newer one
leaves the newer; a batch with two inputs sharing a key keeps the right one, newer stamp first), three
more *Intercepting HTTP* rules (pin what the route does not already match on; a malformed success body
fails as the catalogue exception where the subject parses one; a stubbed body is copied from the
upstream's documented or recorded response), the translated failure asserted as the cause, the
one-event-loop rule, the isolation choice (a fresh store where cheap, rollback, wipe or namespace,
decided by who owns the transaction) and no store client built in a test save one aimed at nothing. The
flat and hex test skills point at these without renumbering. The flat skills gained what the audit found
missing — the ordering guard tested from both directions, rows committed before a run that opens its own
connection reads them, a signed route tested with a bad and a missing signature, a redelivered unit
returned rather than acknowledged, a credential refresh pinned on the renewed token and a failed login,
a run's effect as rows, a file or recorded requests — and lost the FastAPI wrapper template (one
sentence: one test service in five has the trigger) and rules that restated `flat-entrypoint`. The flat
repository template's batch collapse now keeps the newest stamp, so it agrees with a guard wherever one
is added (the guard itself stays prose, per D131), and `flat-layered` names `auth_flow` as the method a
refreshing `httpx.Auth` overrides. Batch 2 (the remaining hex test skills) stays open under item 26.
**Reverse by:** from the parent of the commits that added this entry, restoring the four `flat-test-*`
skills, the `test-principles` sections named above, the hex test skills' rule text in place of the
pointers, the repository template's positional collapse and `flat-layered`'s refresh sentence; each move
is its own commit.

### D137 — The hex test skills keep only what is hex; the runner configuration and the workspace test run have one owner each
Taken under backlog item 26 (batch 2: `hex-test-app-invariants`, `hex-test-application-handler`,
`hex-test-capability-adapter`, `hex-test-domain`, `hex-test-integration-setup`,
`hex-test-repository-contract`), after a six-agent audit, a four-lens verification and a final check.
The suite obligations `hex-test-integration-setup` restated live in `test-principles`: isolation, the
one sanctioned handle, scopes and the guard; the schema from the project's own path where the program
owns it, or from the declared layout where another project does (*Datastore contract* rule 8); the
fixed-namespace store and the planted modification stamp (reliability rules 2 and 4); one case per
parameter, with a separate non-empty test for a discovered set. The hex setup keeps only its three
substitution obligations. `python-toolchain` owns the single `[tool.pytest.ini_options]` block — it
existed in three disagreeing versions — together with `pytest-asyncio>=0.26`, and the async lines and
the plugin travel together, since pytest rejects a key no installed plugin declares under
`filterwarnings = ["error"]`. `python-workspace` runs each member's suite with that member as the
runner's root: under importlib mode that is what makes `tests` name the member's own tree, and a
workspace-wide run resolved every member's `tests.unit.fakes` against the repository root or let one
member shadow the others (verified on a two-member layout); the root block therefore carries no `.`,
and a member with no tests does not break the run. `hex-test-app-invariants` asserts the catalogue's
error shape on every error code the published document advertises — the old declared-versus-published
comparison checked FastAPI against itself — builds each file with `create_app()` under
`tests/unit/restapi/`, and keeps a resolve-nothing construct smoke for a service with no HTTP
entrypoint. Templates mark the natural key, the paged list, the port methods and the relational
constraint key as conditions; the repository contract forces a driver error on a read and a write and
pins the absent row on every lookup; the gateway test covers both halves of a bad body; the domain test
uses `hex-domain-model`'s own value object instead of `Money`; the failure-injection example is a store
outage, and no `InUseError` exists. Declined: moving the fakes rules into `FAKES.md`.
**Reverse by:** from the parent of the commits that added this entry, restoring the six hex test skills,
the `test-principles` additions, the pytest block in each family's setup skill and in
`python-workspace`, and the workspace-wide test run; restoring the declared-versus-published OpenAPI
comparison brings back its framework exemption and a second user of the route-context walk.

### D138 — The maintainer's review of the orchestrator's own decisions (2026-09-29)
The orchestrator logged the calls it made alone while items 11–34 ran (D130–D137) and put seven to the
maintainer. Kept as made: each workspace member's suite runs from its own directory (D137), matching how
the maintainer runs a monorepo's services; the declared-versus-published OpenAPI comparison stays deleted
(D137); log events stay `snake_case` names with the detail in fields (`python-logging`); the
`pytest-asyncio>=0.26` floor stays — a floor, not a pin, at the release that introduced the key the
template writes (`python-toolchain` rule 9); a hex REST service configures logging as the first
statement of `create_app` (D133). Changed, as backlog items: identifiers carried over from the reference
application are renamed (item 42), which also settles the ordering guard's template line; batch writes
leave the templates, keeping one conditional obligation in `persistence` (item 43) — the orchestrator had
kept batching in the flat family on a reading of the item-14 decision that decision never stated; and
review fixes are folded into the commits they correct before a branch lands (item 44).
**Reverse by:** removing items 42–44 from the backlog before they land; each kept call is reversed as its
own entry says.

### D139 — Review fixes to unlanded work are folded before a branch lands
Taken by the maintainer (backlog item 44, D138). A correction to a commit a branch already carries is
committed with `git commit --fixup=<sha>` and folded with `git -c sequence.editor=: rebase -i
--autosquash main` — or onto the `integration/<name>` branch it lands in — before the merge; on an
`integration/<name>` branch itself `--rebase-merges` is added so the merges it combined survive (without
it git 2.39 silently drops them, verified), and folding there happens only while no branch has been
started from it. Recorded in `CLAUDE.md` *Branching*, `/commit` step 5 and `/kickoff`, each pointing at
`git-branching` rule 4 rather than restating it. The merge commit still keeps every commit, but none
fixes another, so `/release` reads no patch for a defect no release carried and meets no unclassifiable
`fixup!` subject. The existing history is left as it is.
**Reverse by:** removing the bullet from `CLAUDE.md` *Branching*, the paragraph from
`.claude/commands/commit.md` step 5 and the clause from `/kickoff`; fixes then land as `fix` commits of
their own and count toward the next patch.

### D140 — Every settings class is built before the process serves or takes work
**Narrowed by D279**: a middleware's own settings class is built while the app is built.
Taken under backlog item 36 and one item-41 leftover, after a four-lens review. Under a composition root
that resolves lazily a settings class was first built by the first operation that needed it, so a
missing variable passed the readiness check and failed that operation. `python-settings` rule 13 now
obliges the root to build every settings class before the program serves or takes work — a lazily
resolving root forces each once at start — and rule 4 points at it; its template sets
`hide_input_in_errors`, since a failed build otherwise echoes a sibling secret. `hex-wiring` rule 2
applies it to each hex entrypoint as a step of its own, not part of building the root (a test builds the
root with no environment): `CONTAINER.md`'s `resolve_settings` walks `SettingsProvider`'s declarations,
so there is no second list to keep in step, and every process sharing one root is deployed with all its
settings — accepted as the cost. `hex-restapi-app` rules 4 and 5 widen (the lifespan runs the check;
`main.py` resolves nothing itself); `hex-architecture`'s entrypoint bullet names the check, so a worker
author meets it; `real_app` never runs the lifespan, and a manual composition root is its own check.
`hex-wiring`'s rules are numbered, its settings section folds into the opening, and its restatement of
the dependency-injection override trap becomes a pointer at `hex-test-integration-setup`.
**Reverse by:** from the parent of the commits that added this entry, restoring `python-settings` rules
4 and 13 and its template's `model_config`; `hex-wiring`'s unnumbered rules, its settings section and the
override-trap text; `resolve_settings` in `CONTAINER.md`; `hex-restapi-app` rules 4–5, its lifespan and
hard stop; the `hex-architecture`, `CONFTEST.md` and `hex-test-app-invariants` sentences; and both index
lines.

### D141 — Small agreed items: no promised blocklist, the secret's owner, the hook header, workspace typing
Taken under backlog items 37, 38, 39 and five item-41 leftovers, after a four-lens review.
`meta-skill-author/CONVENTIONS.md` no longer promises a banned-name blocklist no check carries (37).
`python-settings` rule 9 names the component that unwraps a secret: where one transport is shared by
several components each unwraps its own in its constructor and sends it per request; the rule keeping a
secret out of a URL moves there from `hex-capability-adapter` rule 7, which points at it (38). The
commit-msg hook's header gives the shared recipe only where no hook manager is installed, and otherwise
the manager's own commit-msg stage (`pre-commit install --hook-type commit-msg`), agreeing with
`/install-commit-hook` (39). A workspace type-checks each member from its own directory with the root's
configuration passed explicitly (`--config-file`), rather than trusting mypy ≥1.15 to find it; ruff runs
with no paths; a library distribution ships `py.typed` (`python-packaging` rule 13), and the
untyped-package override is for third-party packages only — the override on a member silently made every
import of it `Any` (reproduced). Also: the untested `is_name_taken` leaves `hex-domain-service`; the
absent-row tests for `update` and `delete` are template lines; `test-principles`' wiring-smoke row is
family-neutral; `CONFTEST.md`'s routing-only sections and two repeated routing bullets go; a root
conftest never imports any entrypoint.
**Reverse by:** from the parent of the commits that added this entry, restoring the blocklist sentence,
`python-settings` rule 9 and `hex-capability-adapter` rule 7, the hook header, `python-workspace`'s
Makefile and prose, `python-toolchain`'s override wording, `python-packaging` without rule 13, and the
hex test-skill text listed above.

### D142 — Batched writes leave the templates; one conditional rule in `persistence` keeps what an agent would not derive
Taken by the maintainer (backlog item 43, D138) with two item-41 leftovers, after a four-lens review.
Writing in chunks came from the reference service; most services write a row at a time. The flat
repository template shows `record(foo)` — one upsert and its translation — and the bind-parameter cap,
chunk constant, `chunk_size` argument, in-batch collapse, per-chunk loop and batch-only tests leave the
templates; `flat-persistence` rules 2–4 go (5–10 become 2–7), and the flat work records each fetched
record in turn, each committing on its own, a rerun completing a partial run because the write is
idempotent by its key. `persistence` gains rule 21 (logging becomes 22): where a write takes a batch —
because the volume, the memory bound or the store calls for it, never by default — it is one statement
per chunk within the store's per-statement limit, counting every value a row binds including a
client-filled default (reproduced: counting only the caller's fields crosses asyncpg's cap and surfaces
as "unavailable"), inputs sharing a key collapsed first; its size is a fact of the store capping any
batch-size setting, and the default a test overrides. `test-principles` *Datastore contract* rule 7
carries both batch tests under its condition, and new rule 9 obliges a test of what each read returns.
`flat-test-integration-setup`'s wipe asks the store for the schema's tables instead of the imported
metadata, sparing the version table, with seeded rows and a further schema named. Neighbour lines that
read batching as flat's scope or as a default (`hex-persistence`, `hex-store-repository` rule 12,
`flat-entrypoint` rule 10, which now streams bounded slices) are reworded.
**Reverse by:** from the parent of the commits that added this entry, restoring `flat-persistence` rules
1–10, its preamble, Other bindings and `REPOSITORY.md`'s batch template, and the renumbered citations in
`SETUP.md`, `TABLE.md` and `flat-test-integration-setup`; `persistence` rules 17, 18 and 21 (logging),
dropping the batched-writes rule; `test-principles` rules 7 and 9 and its layer-table cell;
`flat-test-persistence`'s template, rules 6 and 12–14 and description; `flat-entrypoint`'s batch call and
rule 10; the wipe; `hex-persistence:33`, `hex-store-repository` rule 12, and both index lines.

### D143 — A failure after a committed write is stopped, not raised; a clearable field carries whether it was given
**The clearable field reversed by D163.**
Taken under backlog items 35, 40 and three item-41 leftovers, after a four-lens review. `exception-catalog`
owns the rule, since a flat service needs it as much as a hex one: an effect after the operation's write
has committed, outside what the operation changed — a notification, a publish, disposing of what the
write replaced — has its failure stopped and logged once, or is handed to something that retries it,
because raised it tells the caller a change that happened did not and the retry repeats or conflicts; a
task never awaited is swallowing; an operation idempotent under redelivery may instead fail whole, its
redelivery being the hand-off; an effect that must not be lost is recorded atomically with the write and
delivered by something that retries it; a second store's write that is part of the operation is made
whole under `persistence` rule 3 and propagates. Rule 15 names it. `hex-application` binds it (*After
the store write*: a pointer, the store-neutral outbox binding, only the effect call in its own `try`
after the success event, logged at `error`), command handler rules 5–6 sanction it, `hex-architecture`
lets the application layer log that failure, and `hex-persistence` rule 7 points at it. **Compensation
rule 8 (a post-commit disposal's failure propagates) is reversed**, as are the forbidden `try` of
Compensation rule 1 and command handler rule 5 for such an effect. Handler tests check the command still
succeeds and that a store failure skips the effect, never the log line. Command DTO rule 4: a field the
caller may clear carries whether the caller gave it, apart from its value — stated without mechanism;
the template's `sets_note: bool` has no default so a forgotten flag fails loudly. The REST schema and
endpoint point at it, and a PATCH test sends the field as `null`. `Foo.note` stays, and
`hex-domain-model` says why; the compensation tests inject catalogue exceptions and tell the two apart by
identity; the checklist names no storage backend. Declined: a sentinel type for "unchanged" (a shared
type a family skill must not define) and a `clear_note` flag (it admits a contradictory pair). The
item-41 leftover on folding review fixes was settled by D139 and is removed with these.
**Reverse by:** from the parent of the commits that added this entry, restoring `exception-catalog`'s
description, rule 15 and section; `hex-application` Compensation rules 1 and 8, command handler rules
5–6, Command DTO rules, the create and update templates and *After the store write*;
`hex-architecture`'s table row and check 11; `hex-persistence` rule 7; the endpoint, schema, domain-model
and `hex-test-restapi-endpoint` text; `hex-test-application-handler`'s tests, checklists, description and
`FAKES.md`; and the index lines.

### D144 — Template identifiers are derived by `naming`; an external system is `Qux`; the ordering guard is a marked line
**The `as_of` stamp and the marked ordering guard and test reversed by D169.**
Taken by the maintainer (backlog item 42, D138), after a four-lens review. The flat templates spelled the
reference application's names on top of the placeholders; each is renamed to what `naming` derives. The
external system, named after its aggregate (`foo_api`, `FooClient`, `FooApiSettings`, `FooClientError`,
and python-settings' and exception-catalog's examples), becomes `Qux` — a new CONVENTIONS row: an external
system the service calls, never an aggregate, its names derived by `naming` and its place the family's
layout — with `QuxClient`, `QuxSettings` under `MYAPP_QUX_`, `QuxRequestFailedError` and `qux_stub`. The
record's key `reference` over a wire `ref` becomes `external_id` over a wire `id`; the stamp `observed_at`
becomes `as_of`, fed by the source's own stamp where it has one and the fetch instant only where it has
none; `run_once` returning `RunResult(recorded)` becomes `sync_foos` returning `FooSyncResult(fetched_count)`,
and the webhook's `record_foo` returns nothing behind a 204, since its count was a constant; the repository
write `record` (the single-row sibling of the sample's `record_batch`) becomes `upsert`; `foo_record.py`
and `FooDelivery` become `foo_recording.py` and `FooChangePayload`; `to_foo`, `_to_foo`, `get_engine` and
`get_version` become `build_foo`, `_row_to_foo`, `create_engine` and `read_installed_version`.
`fetch_foos` and `FooPayload` stay, since `naming` derives them as written. `Baz` and `Qux` join the
placeholder lists in `CLAUDE.md`, skills/README.md and meta-skill-author rule 8, which rule 4 and the
CONVENTIONS paragraph now point at. The flat upsert gains `persistence` rule 16's guard as one marked line
(`# only where writes for one key can arrive out of order`) and `flat-test-persistence` the out-of-order
test under the same marker, reversing the presentation D131, D134 and D136 chose; the obligation is
unchanged (Postgres 17: 16 passed with the guard, the out-of-order test fails without it). Review fixes
carried with it: python-settings' credential field marked optional, both repository templates' aliased
import split for ruff's isort, and the update-set test's id annotated for mypy --strict.
**Reverse by:** from the parent of the commits that added this entry, restoring the flat skills
(flat-layered, flat-entrypoint and `HTTP.md`, flat-persistence's templates, the three flat test skills),
`hex-persistence/REPOSITORY.md`'s import, python-packaging, python-settings, python-toolchain,
exception-catalog, python-versioning, test-principles, meta-skill-author (rules 4 and 8, the CONVENTIONS
row and paragraph), skills/README.md and `CLAUDE.md`'s placeholder sentence.

### D145 — Round 2's smaller leftovers: the relay's obligations, Python's own names, and four calls left as they are
Taken by the maintainer (backlog item 47, 2026-09-30), after a four-lens review. `hex-persistence`'s
`UNIT_OF_WORK.md` states what the relay delivering an outbox row owes, where the group includes one: each
row at least once, under the row's own id on every attempt, marked delivered only after the receiver
acknowledges it, so whatever consumes the effect is idempotent by that id; and no order between rows
unless it holds back a key's later rows behind a failed one. `hex-persistence`'s routing now sends the
relay's author there, the file's header names the paragraph as a mechanism-free obligation, and
`hex-application` *After the store write* points at it; `exception-catalog`'s "delivered by something
that retries it" is not restated. The obligations hold in any family; they sit in the hex file as
agreed, and move to a universal skill if a flat service earns an outbox *(superseded by D182: the
relay's obligations are `at-least-once-delivery` rule 6)*. `naming` allows the names
Python's own style gives — exactly `self` and `cls` as a method's first parameter, and `exc` for an
exception in hand, a handler's parameter included — which the maintainer keeps as the language's style;
`cls` elsewhere and `tb` are renamed under item 46. `hex-wiring`'s declaration-order list is bulleted,
so "`hex-wiring` rule N" means only the numbered rules; `python-versioning`'s `version.py` example
declares `__all__`. Left unchanged, each checked: `hex-conventions`' citation of `hex-restapi-app` rule
6 (the rule names the catch-all's place); no test that an entrypoint runs the settings check (checked
by reading); `resolve_settings` walking dishka's `Provider.factories` (a rename fails loudly at start);
`create_engine` keeping its name (no clash inside its module, and every alternative is worse by
`naming`).
**Reverse by:** from the parent of the commits that added this entry, deleting the relay paragraph and
restoring `UNIT_OF_WORK.md`'s header, the two routing lines in `hex-persistence/SKILL.md` and
`hex-application`'s pointer; restoring `naming`'s three kinds; renumbering the declaration-order list;
removing the `__all__` line.

### D146 — A settings module is named for its class, with no carve-out
Taken by the maintainer (backlog item 45, 2026-09-30), after a four-lens review. `python-packaging`'s rule
that a module holding one class is named for it in snake_case now holds for settings classes too, and its
examples show one (`qux_settings.py` → `QuxSettings`). `flat-layered` rule 7 used to require a bare
`settings.py` inside each component's package, and `hex-conventions`' settings row allowed `settings.py`
where a subpackage configured one component and `<component>_settings.py` where it configured several;
both are reversed, so a second upstream no longer renames the first one's module. Templates move to
`qux_settings.py`, `postgres_settings.py`, `db_settings.py`, `redis_settings.py`, `jwt_settings.py` and
`foo_classifier_settings.py`, with their relative imports and re-exports; "never a bare `settings.py`" is
stated once, in `python-settings`, which every service reads. `naming` now says a role suffix alone names
nothing, `Settings` included, so the flat process's bare `Settings` becomes `MyappSettings` in
`myapp_settings.py`, named for the distribution as its `MYAPP_` prefix is (chosen over
`ProcessSettings`), and where `entrypoints/` holds several processes each class is named for its process.
**Reverse by:** from the parent of the commits that added this entry, restoring `hex-conventions`'
one/several split and `flat-layered` rule 7's `settings.py`, renaming the template paths, relative imports
and re-exports back, and restoring `naming`'s role-suffix sentence and `python-packaging`'s examples.

### D147 — Invented abbreviations are spelled out in templates and rule text
Taken by the maintainer (backlog item 46, 2026-09-30), after a four-lens review. `naming` bans dropped
vowels and truncations, and the templates broke that ban, so agents copied `repo=repo`, `cmd` and `sf`.
Every name the catalogue coins is spelled out — `command`, `repository`, `session_factory`, `connection`,
`transaction`, `statement`, `credentials`, `authenticated_client`, `TestInfrastructureProvider`,
`foo_id`, `middleware`, `error_class` for a loop's class, `traceback` for `__aexit__`'s parameter, and
one-letter locals, angle-bracket placeholders and prose "repo", "env", "tech", "infra" — and a name that
would shadow one in scope takes the next clearest (`stored`, `http_client`). `with pytest.raises(...)`
binds `exc_info`, the name the flat templates already used, and hex's driver-code local and context key
become `sqlstate`, as in flat. "Repository" meaning a codebase became "project" where it would read as the
storage pattern (architecture-choice, the reviewer, README). Kept, each checked: `get_current_user`
(FastAPI's idiom) and `exc` (Python's style), both the maintainer's call; `uow` (the pattern's own
acronym, and a module path); `_SRC`/`src` (the layout's directory name); library, protocol and driver
names (`exc.orig.pgcode`, `op`, `sa`, `cwd=`, JWT claims). `naming` now allows a type parameter
(`T`, `S`) beside `i`, `j` and `_`, and the standard library's `exc_type` and `exc_info` beside `exc`.
Renames change no obligation, so they are `refactor`, as item 42's were.
**Reverse by:** from the parent of the commits that added this entry, reverting the rename commits and
restoring `naming`'s single-letter and Python-style clauses.

### D148 — A store's settings class is named for its technology, and holds its credentials apart
Taken by the maintainer (backlog items 48 and 49, 2026-10-01), after a four-lens review. The two families
used two words for one concept: flat's `PostgresSettings` under `MYAPP_POSTGRES_`, hex's `DbSettings` under
`MYAPP_DB_` — beside hex's own `RedisSettings`. In a real service a second relational store arrived next to
`DbSettings` and there was no telling which store "Db" was. Hex's class, module, prefix and fixtures become
`PostgresSettings`, `postgres_settings.py`, `MYAPP_POSTGRES_` and `postgres_settings`, and `naming` says once
that a store's settings class takes its technology's name, never `DbSettings`, and that two stores on one
technology each put the store's own name in front. The two classes also had two
shapes; both now take hex's: one field per credential (`host`, `port`, `user`, `password`, `name`) and a
derived `dsn`, the one place the password is unwrapped, which percent-encodes each credential (hex's
did not, and broke on a password carrying a URL delimiter) and hides input in validation errors — flat's single secret `dsn` field and its
scheme-normalizing validator are gone, and its migration environment and test suite set the five variables.
A platform that injects one URL is left as backlog item 50.
Flat's engine factory still takes the string (`flat-layered` rule 6). Separately, `flat-entrypoint`'s loop
fragment named a `MyappSettings` object nothing built; the fragment now carries its import and its
construction, and the one-run template stays without them. Renames and a template's reshaping change no
obligation, so they are `refactor`, as D147's were; the encoding and the loop fragment are `fix`, and the
naming clause is `feat`.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D149 — A platform's one connection URL is a binding; settings take the form the deployment supplies
Taken by the maintainer (backlog item 50, 2026-10-01), after a four-lens review. D148 left a deployment
whose platform injects one database URL with no line saying how to read it. `flat-persistence` and
`hex-persistence` each gain an `## Other bindings` bullet: the class holds one secret-typed `url` in place
of the five connection fields, a validator on the raw input normalizes it to what asyncpg accepts — its
scheme and `sslmode`, which SQLAlchemy would hand asyncpg as an argument it rejects — and `dsn` unwraps it.
The maintainer also asked that the five fields be read as Postgres's, not every store's: a client that
takes host, port and credentials apart gets no `dsn` at all. `python-settings` now says it once — rule 1,
fields take the form the deployment supplies; rule 10, a derived value exists only where a consumer reads
it; rule 2, a variable a platform names is mapped onto the component's own name by the deployment, never
by an alias in code. A first draft put "the form the consumer takes" in rule 10; review found it
contradicts the Postgres template, whose engine takes one string from five supplied fields.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D150 — A derived connection string stays secret-typed until the engine is built
Taken by the maintainer (2026-10-01), after a four-lens review. `python-settings` rule 7 makes a
connection string with a password in it secret-typed; rule 9 let the derived value that assembles one
unwrap it, and both `PostgresSettings` templates returned a bare `str` that then travelled through the
process definition to the engine, printable by any log field or traceback with locals. Rule 9 now says
the derived value unwraps its parts only to build the string and returns it secret-typed again; the
unwrap happens where the engine, adapter or client is built. Both `dsn` properties return `SecretStr`;
hex's `create_engine(settings)` and flat's `create_engine(dsn: SecretStr)` unwrap it, and so does flat's
integration engine fixture, which builds its own engine (backlog item 51). Rule 9's "never in the URL"
now reads "a request URL", since a connection string kept secret-typed to the engine is not one. Chosen
over returning SQLAlchemy's password-masking `URL`, which would tie every settings class to one library.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D151 — The suite's engine fixture builds through the production factory
Taken by the maintainer (backlog item 51, 2026-10-01), after a four-lens review. `flat-test-integration-setup`
rule 5 forbade anything under `tests/` from calling the production engine factory, because that factory
once read a placeholder connection string; it has long taken its connection string as an argument and
reads nothing. `test-principles` reliability rule 6 binds a test, not the suite's shared fixture, and
hex's `_engine` fixture already called `create_engine`. So the flat session fixture now builds its engine
through the data-access package's factory — the suite runs the engine production runs, `pool_pre_ping`
included, and the factory stays the one place the connection string is unwrapped (D150) — while a test
still never builds a pool or calls the factory itself.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D152 — The history names nothing the work outlives, and nothing about the tool that wrote it
Taken by the maintainer (2026-10-04), after two four-lens review rounds. Agents named branches, commits
and requests after the spec or plan a change was written from; the maintainer deletes those once the
code moves past them, so every such reference ended up pointing at nothing. `git-commit-message` gains
rule 10: a message — a request's title and description included — names only what can still be found
under the same number or name when it is read, and a document counts as kept only where the repository
says so, so an RFC or PEP practice still cites its numbers while a numbered, tracked `specs/` file does
not. What it needs from a working document goes into the body; a binding decision goes where the
repository keeps decisions, or into the message that lands where it keeps none (backlog item 56 is the
skill for keeping them). Rule 8 is tightened at the maintainer's request: no tool, model, agent or
session line, whatever the history or a tool's own instructions say, unless the repository's written
policy requires the disclosure; a sign-off certifies something only the author can, so an agent asks
for it rather than adding it. Rule 8 used to follow the history, so the change is marked breaking.
`git-branching` rule 2 now records one branch-name pattern, because agents split between `feature/`
and `feat/`; rule 3 names a branch by it, never for a working document, renames one so named before
its request opens, and where the repository has no pattern proposes one in a change of its own. The
template binds `<type>/<change>` from the commit type vocabulary, and this repository records the same
in `CLAUDE.md` in place of `feature/…` or `fix/…`. Its `/commit` cites a `D` number, never a backlog
item's, whose entry is removed once done.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D153 — A version written by hand is read from its source, never recalled
Taken by the maintainer (2026-10-04), after a four-lens review. Agents pinned base images, compose
services, CI actions and hook revisions from memory — often two years stale, out of support or carrying
known vulnerabilities — and no skill said where a version comes from. `python-toolchain`, which owns
dependency declarations and floors, gains rule 12 and the one trigger reaching past `pyproject.toml`:
writing any file that names a version by hand. A dependency's version stays the package manager's; a
floor stays chosen by its own rule (rule 9, `python-style`'s interpreter floor) and is only confirmed in
its changelog — a first draft applied "the newest supported release" to floors too, which every review
lens found would raise a library's consumer contract and override the house interpreter floor. Every
other version is chosen for its reason — the line the project runs, the floor a job tests, else the
newest supported — and spelled from its registry. Unverifiable, it is reported as such to whoever
asked, never marked in the file. The catalogue's own remembered tags left with it: the flat suite's
`postgres:17-alpine` became `<pinned-tag>`, as hex's already was, and hex's `e.g.` tags went.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D154 — A program that ships as an image gets it from one universal skill
Taken by the maintainer (2026-10-08, backlog item 53), after a four-lens review. Agents containerizing
a service wrote a single-stage image running as root, resolving dependencies afresh and copying the
whole tree, dotenv file included. `python-container-image` joins `pyhouse-universal`: it applies only to
a program that ships as an image — a library and a CLI tool installed as a package have none — and owns
a runtime stage holding only the installed program, an install of exactly what the lock pins that fails
on drift, one interpreter at one path across both stages, a numeric non-root user with one configured
writable directory, no secret in any layer, an allow-list build context, one image per runnable
distribution and for every environment, unbuffered output, a server listening beyond loopback, a CLI's
arguments appended rather than replacing it, and a stop signal the process acts on. Tags stay
`python-toolchain` rule 12's and compose across members `python-workspace`'s, which now says where a
member's `Dockerfile` sits. Running migrations and a health check are deliberately not stated; what a
process does once signalled is backlog item 58, so the skill names no owner for it yet. The stop signal
is the interrupt one, not a bundled init: measured with Docker 29 on a `python -m` program blocked in
`asyncio.run`, `docker stop` under the default SIGTERM left the process running until it was killed
(exit 137), because the first process in a container ignores a signal it has no handler for; with
`STOPSIGNAL SIGINT` it cancelled the main task and exited at once (exit 130). The line is marked
optional, since a server that handles SIGTERM itself — gunicorn shuts down gracefully only on it — drops
it. The review also caught the workspace variant failing `--locked` as soon as a second runnable member
existed; it now admits every member's `pyproject.toml` and only the source of the members it builds.
The template was built and run for one distribution, for a workspace member beside an unrelated one,
and as a CLI with `ENTRYPOINT`.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D155 — A process that outlives one run stops after the run it holds
**Reversed by D156; the flat loop's stop stays.**
Taken by the maintainer (2026-10-08, backlog item 58), after a four-lens review. `python-container-image`
delivers the platform's stop signal, but no skill said what a loop or a consumer does with it, and the
flat loop template was `while True` around a sleep, which only a kill ends. The rule is the same in both
families and in any long-lived worker, so it is a universal skill, `python-process-stop`, not a rule
per family: a stop request installed first at the entry point for both the termination and the
interrupt signal, no new work once requested, a wait — a blocking receive included — ended at once and
a run in flight never cut, no deadline of the process's own, the longest run within the grace period,
the usual release on the way out, and a clean exit with one event. A one-run process installs nothing —
a run cut short is a failed run the next start makes whole — and so does a process whose server handles
the signal; a server that does not, `grpc.aio`, is a long-lived process like any other. Measured in a
container with Docker 29 on the asyncio template: SIGTERM during a run let the run finish and exited 0;
during the wait it exited 0 at once. The review found the first draft justifying the one-run exemption
with a transaction rule `persistence` does not state, restating the acknowledgement and release rules
the families own, and leaving a consumer's blocking receive outside the stop; each is fixed or reduced
to a pointer. `flat-entrypoint`'s loop snippet now binds the skill, and `hex-wiring` and
`python-container-image` point at it.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D156 — `python-process-stop` is withdrawn before it ships; the flat loop keeps its stop
Taken by the maintainer (2026-10-08), reversing the skill D155 added before any release carried it. The
skill answered no defect seen in a generated service: it grew out of designing the container image,
whose real problem — a first process ignoring the termination signal — `python-container-image` already
solves with its stop signal. What a process does once signalled holds outside containers too, and an
agent's usual loop, cut by the interrupt signal, costs a traceback and a redone run, which the rules on
acknowledgement after success, idempotent writes and atomic files already contain. A skill of its own
was more than that earned. What stays is the defect the review of it found in a template agents copy:
`flat-entrypoint`'s loop ran `while True` around a sleep, so its rule 16 now also says the wait ends on
a stop request while the run in flight does not, and its snippet keeps the binding.
`python-container-image` and `hex-wiring` lose their pointers, and the indexes and counts return to 49.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D157 — A comment or a docstring names only what outlives it
Taken by the maintainer (2026-10-08, backlog item 57), after a review through all four lenses.
`git-commit-message` rule 10 keeps working documents out of the history (D152); the same reference
reaches code as a comment or docstring citing a spec, a plan or a requirement or task number taken
from one, and points at nothing once the document is gone. `python-style`, which owns comments, now
states it under `## Comments` and in rule 10, worded to agree with its git counterpart: what the
repository keeps under a stable number or name may be cited, and a spec or plan committed beside the
code is still a working one, numbered and tracked or not — the line the first draft missed. Test
names stay out: `test-principles` already names a test for the rule it pins.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D158 — A repository adopts the catalogue by writing it into its agents' instructions file
**The `AGENTS.md` branch reversed by D164.**
**`git-branching` rule 9 reversed by D159.**
Taken autonomously on the maintainer's instruction (2026-10-09, backlog item 59), from 78 headless
Claude Code runs and an end-to-end check, after a four-lens review. Installed plugins alone were not
used: on a new service agents committed straight to the mainline (0/6 on a branch), loaded a git skill
in 3 of 16 runs, and the smallest model added its tool's authorship trailer every time and wrote the
service as a handful of ad-hoc modules. A one-line "follow the skills" instruction helped only partly
(14/16; a commit asked for in a second prompt loaded no git skill on the smallest model). A table naming
the skill to load before each kind of work, with the branching decisions recorded beside it, loaded the
git skills 16/16 and branched 6/6. A hook refusing a commit, a branch or a Python write until the skill
was loaded never fired once the table was there, and is not shipped. The trailer survived the table
(5/6) and went only with an explicit line in the instructions file (0/4) — which `git-commit-message`
rule 8 already requires — or with Claude Code's `attribution` setting (0/6). The smallest model also
merged its own branch into the mainline unasked (4/4), so `git-branching` gains rule 9: a change lands
when someone decides it should, never as the last step of making it, with the template line that
carries it into the instructions file (0/2 merges after).
Two commands write it, one per plugin, because `pyhouse-git` depends on nothing and `pyhouse-universal`
must install alone: `/pyhouse-git:adopt` records the mainline, merge method and branch pattern as
`git-branching`'s template block, found by that skill's and `git-commit-message`'s own rules and
confirmed by the person, plus the skill table and the no-authorship line, and sets `attribution` for
Claude Code; `/pyhouse-universal:adopt` writes the table for Python work. Neither chooses an
architecture family; the family's layout skill is named only where the person states the family. Both
write the file the repository's agents already read — `AGENTS.md` where that is the shared one — and
leave it uncommitted. End to end, the commands followed by the scenarios gave 11/11 runs with both git
skills loaded, the work on a branch and no trailer; on a repository whose own file already recorded
squash merging, the command proposed recording that and asked before replacing it. Not covered: agents
other than Claude Code, and sessions longer than two prompts.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D159 — `git-branching` rule 9 is withdrawn before it ships
Taken by the maintainer (2026-10-09), reversing the part of D158 that added it before any release
carried it. The defect behind the rule — an agent merging its own branch into the mainline when asked
only to commit — was seen only on the smallest model, which the maintainer does not use for writing
code; Opus and Sonnet never merged unasked. A rule with no defect on the models in use is a rule
written ahead of need. The template line that carried it into instructions files goes with it, so
`/pyhouse-git:adopt` no longer writes it, and this repository's `CLAUDE.md` drops its citation. The
rest of D158 stands.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D160 — A release note is drafted by an agent that studies the changes, not generated by a tool
Taken by the maintainer (2026-10-10). Wanting a changelog for a Conventional Commits project, the
maintainer weighed git-cliff and chose instead a command in which an agent studies what changed between
releases and writes the note for the people using the project. A tool that lists commit subjects is
what `python-versioning` rule 15 and `git-commit-message` already rule out — the subjects record how
the work was done, not what it changed for a user — while a note written from the diff, the commit
bodies and the decisions record is the document the rule asks for, whoever writes it. `/release-notes`
joins `pyhouse-git`, beside `/release`, since nothing in it is Python: it finds the range from the tags
(per member where members tag separately), reads every version from its manifest at each end, writes
user-facing entries with a break's steps first, and leaves a draft for the person to approve — into the
changelog the repository keeps, `CHANGELOG.md` where it keeps none, and nothing at all where a release
tool owns the notes. Tried on this repository's v0.19.0 and v0.20.0 with Opus (seven runs): the notes
described the plugins' changes in users' terms and left out what was added and withdrawn inside the
range; one early run swapped two unchanged plugins' versions, which reading them from the manifests
fixed (3/3 correct after). A four-lens review added the release-tool, per-member, existing-section and
nothing-visible cases. `/release` and `git-commit-message` now route a release note to the command,
and `CLAUDE.md` records the note's content as the third rule `pyhouse-git` and `python-versioning`
both state.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D161 — No decisions-record skill: agents already keep one well
Taken by the maintainer (2026-10-10), closing backlog item 56 without a skill. The item asked how a
repository keeps the decisions `git-commit-message` rule 10 sends binding choices to; the problem
behind rule 10 — references to specs and plans that are later deleted — was already closed by D152 and
D157. Before writing anything, Opus was run in an adopted repository on a change that makes a binding
decision (six runs). Where a decisions file existed and the instructions file named it, every run added
a new numbered entry in the file's own format marking the old one superseded, and edited no accepted
entry — including the two runs whose prompt never mentioned a decision, which noticed on their own that
the change reversed a recorded one. Where none existed, both runs recorded the binding choice in the
agents' instructions file. A skill would have stated what the model already does.
**Reverse by:** reopening the backlog item, with a run that shows the defect.

### D162 — `flat-test-run-function` is renamed `flat-test-entrypoint`
Taken by the maintainer (2026-10-11). D129 dropped "run function" as a term and kept the skill's name
"for now"; the name was the term's last trace. The skill tests what `flat-entrypoint` writes — the work
end to end, the containment of a process that outlives one run, the framework wrapper and an earned
engine — so it takes that skill's mirror name, as `flat-persistence` is tested by
`flat-test-persistence`. The skill's rules, description and templates are unchanged; every reference in
the flat skills, `test-principles`, `meta-skill-author`, `CONVENTIONS.md`, the skills index and
`CLAUDE.md` moves with it. Entries above this one keep the old name, since they record what was true
when they were taken. A rename is a break for a project that names the skill, so `pyhouse-flat` takes a
minor below 1.0.0.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D163 — A partial update shows `None` as "leave unchanged" only; the clearable field is gone
Taken by the maintainer (2026-10-11); partly reverses D143. The catalogue holds an agent to the
architecture, not to every case of a service's logic: an agent that needs a field it can clear works
that out itself. The clearable field came from consistency between skills, never from a defect seen in
generated code, and most services have no such field. Removed: `hex-application`'s Command DTO rule 4,
the `sets_note` flag on `UpdateFooCommand` and its read in the update handler, and the description's
clause; `hex-restapi-schema`'s presence read from `model_fields_set` and rule 6's clearable branch;
the route's `sets_note` argument and the prose beside it in `hex-restapi-endpoint`;
`hex-test-application-handler`'s `test_update_clears_note` template and checklist line; and
`hex-test-restapi-endpoint`'s PATCH test sending a field as `null`. `Foo.note` stays as the field a
partial-update test leaves untouched (D108), and `hex-domain-model` now says a partial update may leave
or set it. D143's compensation and after-the-store-write rules stand.
**Reverse by:** restoring, from the parent of the commit that added this entry, `hex-application`'s
description, Command DTO rule 4 and update template; `hex-restapi-schema`'s rule 6 and the sentence
under its template; `hex-restapi-endpoint`'s PATCH route and its sentence;
`hex-test-application-handler`'s template and checklist line; `hex-test-restapi-endpoint` rule 2;
`hex-domain-model`'s sentence on `note`; the two index lines; and removing the reversed marker on D143.

### D164 — The catalogue is written for Claude Code alone
**The combined `description` + `when_to_use` limit reversed by D178; the 1,536 cap is `description`'s alone.**
Taken by the maintainer (2026-10-11), partly reversing D120 and D158. Serving other agents came from a
corporate LLM used through opencode, now too rate-limited and too short of context to develop with;
no other agent is in use, so what existed only for one goes. `description` no longer has to identify
a skill without `when_to_use`, since Claude Code reads the two together: the rule keeps `Use when …`,
the trigger first, no bare `: ` and the 1,536-character combined limit, and no skill's frontmatter
is rewritten for the change. Both adopt commands drop the `AGENTS.md` branch D158 gave them — writing
that file where a repository kept it, the `@AGENTS.md` import, bare skill names — and always write
`CLAUDE.md`, at the root or as `.claude/CLAUDE.md` where that is the one the repository has.
`/pyhouse-git:adopt` keeps the line against an authorship trailer, which `git-commit-message` rule 8
requires of any instructions file. The rest of D158 stands. A repository whose section lived in
`AGENTS.md` imported by `CLAUDE.md` needs nothing: a command run again updates the section in the file
it is in, so it never writes a second. One whose `AGENTS.md` nothing imports moves the section into
`CLAUDE.md`, since Claude Code never read it there.
**Reverse by:** from the parent of the commits that added this entry, reverting them.

### D165 — The root of a migration chain is stated once, in `persistence`
Taken by the maintainer (2026-10-11), after the full review of that day; supersedes D85's placement.
The obligation — a new chain rooted at its first real revision with no placeholder ahead of it, and a
baseline only over a schema that already exists, frozen by hand as that schema's definition, written once into
an empty chain and marked on existing stores rather than run through them — holds for any store with
versioned migrations in any family, and `persistence` owns migrations. D85 had each setup skill state it
in its own words because `persistence` did not exist yet (D134), and the two copies had drifted. It is
now named in `persistence` rule 20's lead and stated in its body, so no rule number moves, and its
`when_to_use` asks how a migration chain starts; `flat-project-setup` (its "root of
the chain" paragraphs and rule 8) and `hex-project-setup` (block B's prose, rules 4–5 and the
migration-tool bullet under `## Other bindings`) keep only the Alembic spelling — an empty `versions/`,
`op` calls, `alembic stamp` — and point at it. Both skills' hard stops stay, still routing to the
family's data-access skill. The migration-tool bullet under each skill's `## Other bindings` points at
the rule too, and the setup skills' own rules point at their Alembic spelling rather than restating it.
**Reverse by:** from the parent of the commit that added this entry, restoring both setup skills'
paragraphs, rules and `## Other bindings` bullets, `persistence` rule 20, its `when_to_use` clause and
its index line, and removing the superseded marker on
D85.

### D166 — One authoritative store per record, stated in `persistence`
Taken by the maintainer (2026-10-11), after the full review of that day. `hex-store-repository` rule 1
carried a store-generic obligation — one authoritative store per aggregate, a second store holding only
a derived projection, two stores both accepting writes forbidden — that no flat or universal skill
stated, so a flat service writing one record to two stores as two sources of truth was stopped by
nothing. `persistence` rule 3 now says it for any record, naming a cache or an index on another store as
allowed so it is not read as "never cache": such a copy may be lost and rebuilt from the authoritative
store, and two copies that both accept writes are not allowed. `hex-store-repository` rule 1 keeps its
hex part — the projection behind its own narrower port, and so the protocol-derived file stem — and
points at `persistence` rule 3; its citations elsewhere stay valid. `persistence`'s `when_to_use` asks
whether a cache may take writes. No caching pattern is written:
invalidation and expiry are logic, not structure. D145's "move once a flat service earns it" concerned
the outbox relay, a mechanism the flat family does not have; this is a property of any service with two
stores.
**Reverse by:** from the parent of the commit that added this entry, restoring `hex-store-repository`
rule 1's last sentence and removing the sentence from `persistence` rule 3, its `when_to_use` clause and
its index line.

### D167 — `hex-application` keeps the failure-state exception without its pipeline sample
Taken under the verified full review of 2026-10-11. Command handler rules 3 and 5 as numbered before the
next entry, now rules 1 and 3: rule 3's example (`ProcessFoo`
returning the id while "the READY view comes from `GetFoo`") and rule 5(b)'s inline
`try: <pipeline> except …: entity.status = FAILED; …; raise` described one sample application's
processing pipeline, which most hex services do not have. Deleting 5(b) outright would have tightened
the rule, since rule 5 forbids every `try/except` beyond its three, so (b) stays as one sentence with
no code and no scenario: where the contract requires a later read to see that the operation failed,
the `except` records the failure on the aggregate through its repository and re-raises. Rule 3 keeps
"the caller re-reads through the matching query" without the example.
**Reverse by:** from the parent of the commit that added this entry, restoring rules 3 and 5 of
`hex-application`'s Command handler section.

### D168 — `pyhouse-hex` corrections from the verified review of 2026-10-11
**The file stem each store profile gets superseded by D277**: a repository is named for its port, whatever its store.
Taken under the verified full review of 2026-10-11; the at-least-once create stays with the universal
delivery item. `hex-conventions` block B specified a generator that does not exist — a resource
parameter, type and import per kind, an appendix the project fills in, and a fallback sending an
unknown kind to an `object` client whose factory was a `NotImplementedError` stub, the very stub its own
rule 7 says crashes at app construct. Block B is now the two profiles, what each lays and the file stem
each gets; rule 6 places a new kind under one of them, the fallback is gone, and `hex-store-repository`
speaks of a vendor's package rather than a profile row. "An adapter neither inherits nor imports its
port" was stated in full in six places; `hex-architecture` rule 7 owns it and `hex-domain-ports`,
`hex-persistence`, `hex-capability-adapter`, `hex-store-repository` and `hex-restapi-auth` point at it.
`hex-application`: `caller_id` is the first field of every command and of a query the caller scopes,
not of every query; `hex-restapi-auth`'s `ROUTES.md` decision table now agrees — `_` only for a read
whose result does not depend on the caller, `user` for a command or a read the caller scopes; the three DTO subsections and the two handlers' shared rules 1–2 are one subsection, so
Command handler rules 3–8 become 1–6 and Query handler rules 3–7 become 1–5, and the citations in
`hex-conventions`, `hex-persistence` and `UNIT_OF_WORK.md` move with them; the CRUD tree is marked an
illustration. `hex-architecture` leaves `architecture-choice` and `coupling` to its neighbour list instead of
restating them (`architecture-choice`'s citation of the moved section follows it), and its placement walkthrough is one paragraph above `## Rules`. `hex-domain-model`'s value-object
and enum templates no longer redeclare `Foo` (`FooQuota`, `FooStatus`, as `hex-test-domain` already
had); Enum rule 1's `StrEnum`/`Enum` choice points at `python-style` rule 12; Filter rule 2's reason
was false for an immutable default and is corrected. The JWKS binding in `hex-restapi-auth` puts the
key cache in a client the adapter is built on, since an adapter does not cache. Every hex settings
class carrying a secret sets `hide_input_in_errors` (D140). Smaller: `REVISION.md`'s `alembic check`
passage is two sentences and no longer suggests seed data in a DDL revision; a relational repository's
methods take the port's mode; `hex-store-repository`'s key builder and mappers are module functions;
the mixed-case repository test and `hex-wiring`'s library-choice history are gone.
**Reverse by:** from the parent of the commit that added this entry, reverting it.

### D169 — The flat templates carry no ordering stamp; the obligations stay as rules
Taken by the maintainer (2026-10-11), reversing the template parts of D117, D131 and D144. Two things
that were never the maintainer's grew into flat template lines: the record's stamp came from the
application the family was first written from (`observed_at`, renamed `as_of`), and the webhook was a
test service the review process invented. Reviews judged `HTTP.md` against that webhook and turned each
finding into template code — `FooChangePayload` with `changed_at` (D117, D131), the ordering guard
`where=` and its out-of-order test (D144) — which is a defect becoming a template. The obligations are
real and general, and already rules: a redelivery changes nothing (`flat-entrypoint` rules 9 and 15),
an older write never replaces a newer one (`persistence` rule 16). So `Foo` carries its key and data and
no stamp, in `flat-layered`'s record, `flat-persistence`'s table and upsert, `flat-entrypoint`'s
`build_foo` and `sync_foos` (the fetch instant and the source-stamp paragraph go, and Shape 3 points at
`persistence` rule 16 without naming a stamp), and `flat-test-persistence`'s builder and update-set test; the out-of-order test is
gone. `HTTP.md`'s route takes `FooPayload` and calls `record_foo`, which writes only what the body
carries; the signature check stays prose under rule 9. The guard survives as one sentence in
`REPOSITORY.md`, and `flat-test-persistence` rule 13 still requires `test-principles`' out-of-order test wherever the
condition holds, the update-set test's second write then carrying the newer stamp; its description and
both index lines say so. `QUESTIONS.md`'s flat "webhook receiver writing to one
table" becomes "an HTTP endpoint that proxies one third-party API and stores nothing". A scheduled
ingest of one API into one table was considered first and dropped: it is Shape 1's template itself, so
it measures nothing the template does not already show, and with the webhook gone no test service would
be triggered over HTTP. D117's markers on Shape 1's optional blocks, D131's rules and D144's
renames stand.
**Reverse by:** from the parent of the commits that added this entry, restoring `flat-layered`'s `Foo`,
`flat-persistence`'s `TABLE.md` and `REPOSITORY.md`, `flat-entrypoint`'s work template, its source-stamp
paragraph, Shape 3's clause and `HTTP.md`, `flat-test-persistence`'s template, prose and rule 13,
`flat-test-entrypoint`'s idempotence paragraph, the two index lines and the `QUESTIONS.md` row; and removing the reversed
markers on D117, D131 and D144.

### D170 — The flat skills point at their rules' owners; a consumer never swallows a failed unit
Taken by the maintainer (2026-10-11), from the verified full review of the flat plugin. Restatements
become pointers to the rule's owner: `flat-layered` rule 6 to `python-settings` rule 13, rule 8's and the
firewall paragraph's engine exemption to `flat-entrypoint` durable obligation 8, and rule 4's
second-store half to `flat-persistence` rule 5, which no longer cites rule 4 back, so the two do not
point at each other, and which now states that each store's package is named for its technology and has
its own connection factory; `flat-persistence` rule 1 to `flat-layered` rule 3 and rule 3 to one line on the
engine factory, both numbers kept because `REPOSITORY.md` and `SETUP.md` cite them; `flat-project-setup`'s
development dependencies to `python-toolchain`'s template, which carries the `pytest-asyncio` the row had
lost, and its pytest block to `python-toolchain` (D137). `flat-entrypoint` rule 12's atomic file write
moves to `flat-layered` rule 14, beside the writer class it governs, leaving rule 12 a pointer so rules
13–16 keep their numbers; its local-state half goes, since no test service keeps state between starts.
The containment template is now the loop's alone: a consumer that copied it acknowledged a failed message
and lost it, so the prose says a consumer returns the failed unit (rule 15). It names no skill for
at-least-once delivery, because none exists yet. The loop template's placement comments, which landed in
`__main__.py` as written, become prose between three blocks (`meta-skill-author` rule 4). The trigger
table's first row covers a run started by hand from the command line, pointing at `python-settings`
rules 13 and 15, with no new rule. A module in a subpackage imports the catalogue, and the work module
beside it at the package root, as `..` (`python-packaging`, *Relative vs absolute*), as the hex templates
do; `__main__.py` imports its sibling modules with one dot, and a module in `entrypoints/` the package
root's modules with two; tests outside the package stay absolute. Closing an engine and a pool points at
`flat-entrypoint` rule 14, and the atomic write moves to `flat-layered`'s row in the skills index. `StorageWriteRejectedError`, `StorageUnavailableError` and
`InvalidPayloadError` each state their parent, the root, in one line of prose.
**Reverse by:** from the parent of the commits that added this entry, restoring `flat-layered`,
`flat-persistence` (`SKILL.md`, `REPOSITORY.md`, `SETUP.md`), `flat-entrypoint` (`SKILL.md`, `HTTP.md`),
`flat-project-setup` and `flat-test-integration-setup`.

### D171 — How to find a merge method is `git-branching`'s; the hook follows git's own cleanup
Taken during the `pyhouse-git` fixes from the full review of 2026-10-11. How to find a repository's
merge method where nothing records it — the forge's setting, then the mainline's shape, then ask — moves
from `git-commit-message` rule 9 to `git-branching` rule 2, which owns recording the method; rule 9
keeps what each method obliges a message to be and points there, and `/commit` and `/pyhouse-git:adopt`
point at rule 2. The fixup-and-autosquash sentence D121 kept moves whole, the git 2.44 caveat included,
from beside the template to an unnumbered paragraph beside rule 4, the rule it carries out, so the
rule itself ends at its obligation. The `commit-msg` hook now checks the message git will actually
store rather than always stripping `#` lines: git strips them only when it cleans up in strip mode,
which by default means an editor ran, and it tells a hook that none did by setting `GIT_EDITOR` to
`:`, so under `-m` and `-F` a `#` line is kept and checked. Where an editor ran, the hook cuts at the
scissors line, as git does under `-v` and in scissors mode, which keeps the `#` lines above it; under
`-F` git cuts nothing, and neither does the hook. A `--cleanup` flag
and a non-`#` `core.commentChar` are invisible to a hook, and `/install-commit-hook` says so. Reading the raw
file unconditionally was rejected: in an editor the subject is typed above git's own `#` template, so
every editor commit would fail the blank-line check. The hook also accepts a type in any case
(Conventional Commits item 15); writing lowercase where nothing is settled stays `git-commit-message`
rule 7's. `/release` finds the last release with a `--match` pattern built from the repository's own
tag spelling, and `/release-notes` points at it, since both had taken the nearest tag of any kind.
**Reverse by:** from the parent of the commits that added this entry, restoring rule 9's method-finding
sentence and the template-side fixup paragraph in `git-branching`, and the hook's unconditional `#`
stripping and lowercase-only type.

### D172 — `pyhouse-universal` corrections from the verified review of 2026-10-11
Taken under the verified full review of 2026-10-11. `architecture-choice`'s two lists of the universal
skills that still bind had omitted `persistence`, `coupling` and `python-container-image` while calling
themselves the whole; both now say "every universal skill whose subject the project has", and its
closing section counts six cases, not five. `exception-catalog` routes a client's error translation to
its own rules 8–10 and the client class to the family or the project's own layout; its catalog template
marks `NotFoundError` and `UpstreamError` `# only where …` instead of hedging in prose — both stay,
since rule 10, the fallback example and nine family files rely on them — and its translation example
stringifies `foo_id` like the fallback beside it. `meta-skill-author` said the listing had no total
budget; a Claude Code 2.1.296 debug log on 2026-10-11 reported "Skill listing over budget: 63 skills,
38145 chars > 30000 budget", past which the least-invoked skills keep only their names, and the
catalogue's `description` + `when_to_use` pairs measure ~36,100 characters, ~737 a skill. Only the fact
and the figure changed; what to do about it is a separate decision. `persistence` rule 8 drops the
clause on which spellings a key's source merges. `python-packaging` rule 9 lets a module directly under
an application's root be imported by its own path, since carve-out 1 forbids re-exporting it; its
restated list of frozen names, which had drifted from `naming`'s **Renaming**, is a pointer; its opening
no longer claims naming. `python-settings`' dotenv marker adds "never in a CLI tool" (rule 2);
`python-toolchain`'s optional-line marker sits on its own line, apart from the floor's reason;
`python-versioning`'s `version.py` template is one sentence. `python-versioning` and `python-workspace`
send schema evolution to `persistence` for rules and to the family's data-access skill or the project's
own layout for files. `python-workspace` marks the library group and `myschema` as present only where
members share a library. `test-architecture-rule` ties its `sys.exit` allow-list example to
`exception-catalog` rule 13 and labels rule 2's three name forms by meaning rather than by family. The
hard stops in `naming`, `python-packaging`, `coupling`, `python-logging`, `test-principles` and
`python-workspace` that routed only to a family also name the project's own layout. The reviewer
agent's restated ownership list is a pointer to the table, and `/adopt` leaves the package row out
whenever no argument names the family, whatever the tree looks like. `python-workspace`'s Makefile
loses its `help` target and the `## …` notes on its targets, whose reasons the prose already gives,
and its rule 1 heading says libraries and runnable members never share a group; `python-toolchain`'s
three async pytest keys carry their `# only where …` markers on lines of their own.
**Reverse by:** from the parent of the commit that added this entry, reverting it.

### D173 — `python-versioning` rule 13 states the tag and the aggregate number
**How the aggregate moves superseded by D277**: by the strongest change that reaches its own users, a break included.
Rule 13 said members version independently and lockstep is right only where one artifact ships them
all, but which tag names a release and how an aggregate number moves were written only in `/release`,
in `pyhouse-git`, so a project carrying `pyhouse-universal` alone never saw them. Rule 13 now says a tag
names exactly one released thing — `<member>-v<version>` per member released separately, one
`v<version>` naming an aggregate where one artifact ships every member — and that the aggregate moves
whenever a member does, by a minor if any member moved by a minor or more, by a patch if every member
that moved only patched. No section and no template: the mechanics stay in `/release`. It is the fourth
rule stated in both `pyhouse-git` and `pyhouse-universal`, worded to agree, and `CLAUDE.md`'s list of
them names it.
**Reverse by:** from the parent of the commit that added this entry, removing the sentences from rule
13 and the fourth instance from `CLAUDE.md`.

### D174 — "No comments" reaches every file the project writes by hand
`python-style`'s **Comments** bound source, migrations and tests, and nothing bound the
`pyproject.toml`, Dockerfiles, compose files, CI workflows, hook configurations and scripts an agent
writes, which filled with comments. The rule stays owned by `python-style` rather than split across
those files' owners: **Comments** gains a bullet and rule 10 a sentence — the source form holds in
every file the project writes by hand, and a comment a tool generated (`alembic.ini` after
`alembic init`) is not the project's writing. Because `python-style`'s description does not fire when
such a file is written, `python-toolchain` and `python-container-image` each carry one pointer line to
it. `python-workspace`'s root `pyproject.toml` template held three notes to the copier as comments,
which would have landed verbatim; they are prose under the block. The `# only where …` optional-line
markers stay: they mark a line, not a comment to copy.
**Reverse by:** from the parent of the commit that added this entry, reverting it.

### D175 — A universal skill owns at-least-once delivery
Taken under the verified full review of 2026-10-11, as the maintainer agreed, and corrected by a
four-lens review of the branch. What a program owes a unit another party delivers until it is
acknowledged was stated only in the flat family and in different words — `flat-entrypoint` rules 9, 11
and 15 and Shape 3 — while `hex-architecture` had only acknowledge-after-the-handler and a create's
identity, and no bounded redelivery or dead letter at all. Both families have consumers, so D145's
condition for a universal owner is met. The new `at-least-once-delivery` is unprefixed, a reference
skill with five rules and no template, since a redrive policy is deployment configuration rather than
code. Rule 1: a unit is acknowledged only once its effect is committed and a failed one is returned;
where the acknowledgement is an offset, none is committed past a failed unit until it is dead-lettered,
and where the mechanism redelivers only when asked, as a stream's pending entries, the consumer claims
them back so a failure reaches the bound.
Rule 2: redelivery is bounded and ends in a dead letter the operator reads. The first draft put the limit
and the destination in the broker's configuration alone, which is false for a log read by offset (the
consumer publishes to a dead-letter topic), for a stream whose pending entries count deliveries but set
no limit, and for a queue with no delivery limit whose death history travels with the message. So the
count is the mechanism's where it keeps one or travels with the unit, never a counter held in the
process; the limit and destination are declared in the mechanism's configuration where it has a redrive
of its own and otherwise in the consumer's settings, the consumer then moving the unit to the dead
letter and only then acknowledging it; a unit that can never succeed goes there directly where the
mechanism allows; a retry around the work that never hands the unit back is the entrypoint's retry, not
a redelivery. Broker spellings appear only as examples, outside the bold lead. Rule 3: a redelivery
changes nothing, identity and values coming from the unit, and a unit already applied is acknowledged
rather than failed as a conflict. Rule 4: arrival order is not the record's, pointing at `persistence`
rule 16, which stays the store's side; a unit with no stamp writes the source's current state or keeps
one writer per key. Rule 5: a third party's signature is verified over the raw body before parsing, a
signed timestamp's tolerance included. A table says which rules bind for a broker or stream, a signing
third party and an unsigned trusted one, both senders taking rule 2's answer to a failure. The first
draft excluded "a poll", which caught every consumer that polls its broker; the exclusion is now a
source that keeps no delivery state for the reader — a table, an API, a file listing — and a broker or
stream read by polling is still delivering, in the table, the hard stop and `flat-entrypoint` rule 15.
Rule 14's phrases travel verbatim from `flat-entrypoint` rule 15 ("neither acknowledged as done nor
retried without bound", "a second delivery of a unit already applied changes nothing", the
lost-silently and blocks-everything sentences). The name follows `naming`'s four steps: the sentence is
"what a program owes each unit a sender delivers until it is acknowledged"; the head noun *delivery*;
the qualifier separating it from the sending side and from a read of a source is the guarantee the
rules answer, *at least once*; *message* was dropped because a webhook request is not a broker's
message and the word would scope the skill to brokers, *inbound* because it says less to a reader than
the guarantee does. The families keep the spelling and point. `flat-entrypoint` rule 15 keeps its
number, cited by `flat-test-entrypoint`, and is reduced to flat's own: the wrapper acknowledges once the
work returns, returns the unit when the work raises, sends a malformed one to the dead letter where the broker allows it, and the loop's containment
function is never handed to a consumer; rule 9's third-party sentence cites rules 3 and 5, and Shape 3 and the
containment paragraph D170 added cite the skill. `flat-test-entrypoint` rule 6 tests a consumer through
the function that handles one delivered unit, never the loop's contained run. `hex-architecture`'s
consumer line keeps acknowledgement and the create's identity (`hex-application` command handler rule
6), adds that a redelivered create meeting its first delivery's record is acknowledged as done, and
obliges a create a delivered unit drives to resolve a conflict on its own identity as nothing to do
(`persistence` rule 15) — required there because rule 15 allows refusing, and `hex-persistence`'s
plain insert maps a duplicate id to `ConflictError`, which would reach the consumer's scope and the dead
letter. `hex-persistence`'s `REPOSITORY.md` rule 8 gains one prose line, no second template: such a
create does nothing on a conflict on `id` while every other unique constraint still refuses, and a
create driven by a request keeps the refusing insert. `hex-architecture` points at the skill for the
rest; its central scope's outcome list says the unit returned or rejected
rather than "a retry or a dead-letter". Hex has no test rule for either, recorded as a proposed backlog
entry. `exception-catalog` rule 15 and `persistence` rule 16 keep their obligations; the first names the
skill beside "idempotent under redelivery", the second's skill gains a neighbour line. The outbox and
its relay stay in hex (D145); the skill routes the sending side away *(superseded by D182: the skill
owns the relay as rule 6)*. No `when_to_use` is written, the
description stays under 1,024 characters, and no `## Other bindings` is written, a reference skill
having none.
**Reverse by:** from the parent of the commits that added this entry, deleting
`plugins/pyhouse-universal/skills/at-least-once-delivery/`, its two index entries, its ownership row and
the counts, and restoring `flat-entrypoint`, `flat-test-entrypoint` rule 6, `hex-persistence`'s `REPOSITORY.md` rule 8, `hex-architecture`'s
consumer, outcome and neighbour lines, `exception-catalog` rule 15, `persistence`'s neighbour list, the
plugin's description and the backlog's proposed entry.

### D176 — The HTTP binding is httpx2, stubbed by respx through pytest-httpx2
**The stub choice, and the floor left unwritten, reversed by D181.**
Taken during the 2026-10-11 run, the maintainer away. httpx is stalled — last stable 0.28.1 on
2024-12-06, only `1.0.devN` since, and its transport httpcore last released 1.0.9 on 2025-04-24 with
open defects in a long-lived pooled `AsyncClient` and in cancellation, the two things the templates do.
httpx2 (2.13.1 on 2026-09-23) is its continuation under a renamed import, httpcore vendored as
`httpcore2`, and keeps every name the templates use: `AsyncClient`, `ASGITransport`, `MockTransport`,
`Auth`, `HTTPError`, `HTTPStatusError`, `TimeoutException` and the transport errors. aiohttp was not
taken: httpx also serves as the in-process FastAPI test client over `ASGITransport`, which aiohttp has
no counterpart for, and its client API is not a rename. Every template and the prose naming the library
move to `httpx2`; no rule changes. respx 0.23.1 alone does not intercept httpx2 — the request goes to
the network. `pytest-httpx2` 1.0.0, by respx's author, registers an `httpcore2` mocker and ships the
`httpx2_mock` fixture, a `respx` router: a test function takes the fixture (`hex-test-capability-adapter`),
and a fixture that must own the router enters `respx.mock(..., using="httpcore2")` itself
(`flat-test-service-client`). That form installs no mocker unless the plugin is loaded — with
autoloading off, or the package dropped as unimported, every request reaches the real network — so the
flat conftest loads it by name in `pytest_plugins`, which also fails the run at import when the package
is missing; the fixture form fails loudly on its own, as a missing fixture. Every response handed to
respx is respx's own (`.respond(...)`, `respx.MockResponse`) and a transport error is passed as
`side_effect=`; respx rejects an `httpx2.Response` anywhere, so the parametrized response case in
`hex-test-capability-adapter` is parametrized over bodies, and its call record holds `httpx.Request`s. `httpx2.MockTransport` was not taken: it
needs the transport injected into every client a process definition builds, which changes production
code for a test. respx itself still requires httpx, so a project on this binding keeps httpx and httpcore
installed in its development environment, test-only; the running code imports neither. No floor is
written (`python-toolchain` rule 9), since none marks a known break: every httpx2 release from 2.0.0
carries the names the templates use, the one earlier release is an empty 0.0.0 placeholder no resolver
picks unconstrained, pytest-httpx2 has a single release, and respx had no floor to keep.
`flat-project-setup` and `hex-project-setup` both name `respx` with `pytest-httpx2` as development
dependencies; respx stays listed because the tests import it. `flat-project-setup`'s HTTP-trigger row
brings `httpx2` as the in-process test client where no upstream client already brings it. `httpx`, the predecessor with the same
API, is folded into the existing different-client bullet of each production binding's
`## Other bindings` (`hex-capability-adapter`, `flat-layered`), beside aiohttp with aioresponses; the two
test skills keep a bullet of their own for it, because an httpx2 stub does not intercept an httpx client
and the stub changes with it. The import checker's package list names `httpx2 pytest-httpx2` in place
of `httpx`.
**Reverse by:** if respx supports httpx2 natively, drop `pytest-httpx2` and `using="httpcore2"` and return
to `@respx.mock`; if pytest-httpx2 breaks, move the stubs to `httpx2.MockTransport`; to return to httpx,
revert the commits that added this entry.

### D177 — A universal skill owns the command line, bound to typer, named `python-cli`
Taken under the maintainer's agreement of 2026-10-11 to a universal CLI skill, with typer as its
binding; the open points were settled without the maintainer. Nothing in the catalogue said how a
command is shaped, which exit code an outcome leaves, or how a CLI is tested, though the universal
skills already held for one — the command's entry function as composition root and per-invocation
values as arguments (`python-settings` 13, 15), no dotenv and a shipped tunable default (2, 5), the
result on stdout and logs on stderr (`python-logging` 1, 3), the console script (`python-toolchain`),
the house floor (`python-style`), nothing built at import (`python-packaging` 8), and the exit code as a
transport outcome mapped at the boundary through the class's ancestry (`exception-catalog` 6, 13). The
new skill points at each of those, each opened and confirmed first, and owns seven rules: the thin
command over one typed function; the exit-code map written once, zero for success alone and the root's
code distinct from the interpreter's `1` and the parser's `2`; an unexpected exception never caught to
be mapped, and the library's own traceback rendering off; commands never importing one another; the
command line as a CLI tool's published surface, whose changes `python-versioning` prices and whose
shipped exit codes are never reassigned; the in-process test through the runner; and a command on a hex or flat
service as one more entrypoint calling the same handler or run.

**The name.** Working name `cli-entrypoint`, derived again under `naming`. Sentence: "the rules for a
program's command-line interface — its commands, their exit codes and their test". Head noun:
*interface*, spelt `cli`. Qualifier: the universal skills for a concern every Python program of a kind
has are `python-*` (`python-settings`, `python-logging`, `python-toolchain`), and the plugin needs no
family prefix. Deleted: *entrypoint* fails test 4 against `flat-entrypoint`, a sibling it would differ
from by one qualifier while owning a different thing (the CLI is one trigger among several there), and
bare `cli` fails test 6, matching every `client`. Result: `python-cli`.

**One template, the app module.** `src/myapp/cli.py` holds the app —
`typer.Typer(pretty_exceptions_enable=False, add_completion=False)` with a no-op `@app.callback()` —
the map, a decorator every command passes through (logging set up first, a catalogue failure logged
once, rendered on stderr and exited with its code) and one command calling `export_foos(destination)`.
The decorator, not a `main()` around `app()`, is the one place because `typer.testing.CliRunner`
invokes the app's command and never a wrapper around it, so a mapping outside it would go untested;
and not a group subclass, because typer makes a lone command the program itself and uses no group.
The callback makes the app a group from the start, so the first command is a named subcommand and a
second one does not change how it is invoked (rule 5); typer otherwise answers `myapp out` for a lone
command and refuses `myapp export out` with `2`, and the reverse once a second command exists.
Completion is off because typer otherwise adds `--install-completion` and `--show-completion` to every
app, and under rule 5 they would be published surface the tool never chose. `NotFoundError` and its
import are marked "only where a caller must tell it apart", and a tool that raises no catalogue error
has no map. A client the function needs is described in prose, not templated: the command builds it
from its settings, opens it for the call and closes it, and on a family service the family's
composition root builds it — a template line building one would have left it open and contradicted
rule 7. Commands sit in that module until they outgrow it — the agreed "one module per command" became
rule 4's "never import one another, registered by the one app module", because a module per command
is ceremony for the one- to three-command tool most CLIs are, and the template would otherwise break
its own rule.

**The test is prose.** Every CLI has the test, but its file is everything the function behind the
command needs substituted, which differs per tool; what is house-shaped is the `invoke` call and two
literal asserts, stated as a sentence with the commands whole. Checked in a scratch project with typer
0.27.3, click 8.5.0, structlog 26.1.0 and rich 15.0.0 installed, under `python -I`. Seven runner tests
passed:
- success, with stdout `"3 foos exported\n"`;
- a refinement of `NotFoundError` exiting `4` with its message ending stderr;
- the same failure again in a second test of the same module;
- a class mapped only through the root exiting `3`;
- a `RuntimeError` reaching `result.exception` with exit `1`;
- a missing argument exiting `2`;
- `--help` carrying no completion option.

With a logging setup that kept the stderr present at its first configuration, both failure tests exited
`1` with `ValueError('I/O operation on closed file.')`, which is why the skill states that the setup
writes to the stderr current at each event. The same app run as a subprocess gave the same codes: the
interpreter's plain traceback for the bug and, with `pretty_exceptions_enable` back on, a boxed rich
panel quoting the source. `python -m myapp.cli export out/` ran nothing and exited `0`. The template
passed `mypy --strict` and the house ruff selection at line length 120.

**No real CLI was available to check against.** The maintainer was unavailable, so the rules were
walked through the universal test services instead. A CLI tool: every rule binds, and rule 7 does not
arise. A CLI-triggered flat export from an object store: the command calls the run function
`flat-entrypoint` defines, built by that family's composition root, and maps the upstream error's
class to its code; rules 1, 2 and 7 bind. Where its scheduler also runs it, the scheduler runs the
console script, so one exit contract holds, and a process definition's own exit stays the family's. A
library with no entrypoint and a hex REST service with no command have no CLI, and the skill does not
fire. Reviews through these services found the following, now addressed:
- a failure test asserting a whole-stderr literal breaks on the log event before the message;
- nothing told a CLI tool from a service that a command triggers, now one sentence in
  `architecture-choice`;
- the root's code sat outside the map;
- rule 2 restated `exception-catalog` rule 13, and now points at it;
- `log.error` spread `context` into the event's own fields, and now carries it as one `context` field.

`architecture-choice` routes a CLI tool's commands here while still giving it no family and no layout
for a large command tree.

**Neighbours brought into line.** These lines contradicted or bypassed the new owner:
- `python-toolchain`'s "one console script per command" is now one script naming the app for a CLI
  tool, and `python-container-image`'s neighbour line follows.
- `python-versioning`'s surface line names a CLI tool's command line as `python-cli`'s.
- `test-principles`' CLI entrypoint layer, which read as a subprocess run, is now in process through
  the library's runner.
- `naming`'s frozen contracts list CLI commands as well as flags.
- `exception-catalog` routes a class's exit code to the map here.
- `flat-project-setup` no longer gives a CLI tool one console script per command.
- The plugin manifest's description names the skill.
- `CLAUDE.md`'s checker install list gains `typer`, without which the template's imports go unchecked.

The family pointers are one sentence each in `hex-architecture` and `flat-entrypoint`.

**Reverse by:** from the parent of the commit that added this entry:
- delete `plugins/pyhouse-universal/skills/python-cli/`;
- remove its row in `meta-skill-author`'s ownership table, and set that skill's listing figure back to
  ~37,500;
- remove its line under Universal in `CONVENTIONS.md`, and set its counts back (51 → 50 skills,
  Universal 17 → 16, the packaging table's 17 → 16);
- remove its row in `skills/README.md`, and set its counts back (51/49 → 50/48, Universal 17 → 16,
  the plugin row 17 → 16);
- in the top-level `README.md`, set "Forty-nine" back to "Forty-eight" and the plugin row 18 → 17, and
  drop its clause;
- in `CLAUDE.md`, set 51/49 back to 50/48 and the layout block's 18 (17 + meta) to 17 (16 + meta), and
  drop `typer` from the install list;
- remove the `python-cli` sentences in `architecture-choice`, `python-toolchain`,
  `python-container-image`, `python-versioning`, `test-principles` and `exception-catalog`;
- in `naming`, set "CLI commands and flags" back to "CLI flags";
- restore `flat-project-setup`'s console-script sentence;
- drop the plugin manifest's clause;
- remove the `python-cli` sentences in `hex-architecture` and `flat-entrypoint`.

### D178 — Descriptions stay as they are; `when_to_use` folds into `description`
Measured on 2026-10-11 (Opus, `claude -p`, a scratch hex project, the checkout's universal, hex and
`pyhouse-git` plugins loaded with `--plugin-dir`, user settings excluded). The skill-listing budget is
30,000 characters, Opus and Sonnet alike; the catalogue's 41 skills then loaded took ~29,500 of the
38,145 listed, and 14 of the 23 `hex-*` skills were listed by name alone (`hex-restapi-endpoint`,
`hex-store-repository`, `hex-wiring`, every `hex-test-*`, …). `skillListingBudgetFraction` in a
project's `.claude/settings.json` takes effect. Over 39 runs — three prompts naming the artifact, five
not naming it, the default budget against 0.02, three repeats for the second set — the skill loaded
never differed between the conditions: names carry the routing. The adopt section widened what was
loaded (`hex-architecture` first, then universal skills) at 1.5–4× the turns. Not measured: what the
agent then wrote, and models other than Opus.

So descriptions are not shortened, and `when_to_use` leaves the catalogue: Claude Code only appends it
to `description` under the same cap and the same budget, and claude.ai and the Skills API reject the
key. In the 20 skills that carried it (a search finds 21 lines, the 21st being the placeholder in
`meta-skill-author`'s frontmatter template), its text was appended to `description` by script with the
join Claude Code's listing already used, ` - `, so each skill lists exactly as before. Texts that
opened "Also when …" or "Also fires on …" keep it, and the six that opened on a bare phrase ("Naming a
variable …", "Which layer does this class go in …") keep that too rather than being reworded. Every
result still opens `Use when …`, is one paragraph, has no bare `: `, parses as YAML and stays within
1,536 characters (the longest, `persistence`, is 1,517). Nine now exceed 1,024.

`meta-skill-author`'s "Length" section planned to 1,024 as a safe ceiling. That figure is the Skills
API's, a channel D164 stopped serving; trimming nine descriptions to it would cut trigger phrasings,
which the measurement says cost nothing to keep. The ceiling now reads 1,536, `description` alone. The
field is listed under "deliberately not used", with where its phrasings go instead; the publishing
caveat keeps `paths` only; the listing figure is re-measured over all 51 skills as description only
(~38,300, ~750 a skill — unchanged, since the listed text is the same). `skills/README.md` no longer
says there is no total budget. The top-level `README.md` tells a user the catalogue takes most of the
budget and how to raise it; `/pyhouse-universal:adopt` does not write the setting. `/commit` step 2
checks the key is absent and the 1,536 cap.

**Reverse by:** from the parent of the commit that added this entry, reverting it — each skill's
`when_to_use` is the text after its description's last ` - ` join.

### D179 — `at-least-once-delivery` says which delivery guarantee its rules bind
Taken by the maintainer (2026-10-11), reviewing the run that added the skill (D175): why one skill for
one guarantee rather than one on choosing among them. Because the choice is rarely the program's. At
most once — acknowledging on receipt — is a legitimate choice only where losing a unit costs nothing,
and its code needs no rules; exactly once, where a broker offers it, holds inside the broker (its
transactions, a deduplication window over what is sent to it) and never reaches a write the program
makes elsewhere, so an effect applied once is at-least-once delivery with rule 3's idempotent effect. A
skill on choosing would be one rule this skill already has plus a broker reference. So the skill keeps
its name and gains a short `## Which guarantee` section placing its rules: at least once is what they
bind, and a client default that acknowledges before the effect (a task queue acking before the task, a
timer-driven offset commit) is rule 1's defect; at most once is a recorded choice that leaves rules 4
and 5 binding; a broker's exactly-once removes no rule. Its description gains the trigger phrase.

**Reverse by:** removing the section and the phrase.

### D180 — hex tests a create that a delivered unit drives
Taken by the maintainer (2026-10-11): a hexagonal service driven by a queue had no test obligation for
the redelivered create that D175 made it resolve rather than refuse, while flat tests a delivered unit
in `flat-test-entrypoint`. `hex-test-application-handler` gains a conditional coverage group: the same
command handled twice returns the unit's id, raises nothing and leaves the one entity, and its create
test asserts the command's id. Its Fakes rule 6 and the fake template make `create` do nothing when the
id is already stored, checked before any natural key, as the real insert does — without it the new test
fails against a correct handler, which review reproduced. `hex-test-repository-contract` rule 5 pins
that a second entity under the first's id changes nothing while the natural-key conflict still raises.
The consumer's own acknowledge-or-return test stays with the adapter that handles one unit; hex has no
consumer shell skill, so no template is added. The repository's `create` template keeps the refusing
insert, and `REPOSITORY.md` rule 8 states the conditional form — a marked line would change the
statement's import for every service.

**Reverse by:** removing the coverage group, the Fakes rule 6 sentence, the fake's id check and the
rule 5 sentence.

### D181 — The HTTP stubs are httpx2's own `MockTransport`; httpx2 takes a floor
Taken by the maintainer (2026-10-11), reversing D176's stub choice. D176 refused `httpx2.MockTransport`
because it needs the transport injected into every client a process definition builds. It does not: in
every test template the test itself builds the `httpx2.AsyncClient` and hands it to the code under test
— the client and the adapter are handed their transport and never build one — so `transport=` goes into
that fixture and no production line changes. What the respx binding cost is gone with it: a third-party
plugin with one release, a mocker that patched httpcore2 only when that plugin was loaded (so the flat
conftest had to load it by name, and the fixture order mattered), respx's own response type in place of
httpx2's, a call record of `httpx.Request`s, and httpx and httpcore installed test-only beside httpx2.

**The shape, one style in all three templates** (`hex-test-capability-adapter`,
`flat-test-service-client` with its conftest, `flat-test-entrypoint`). Two function-scoped fixtures — a
list the stub records each `httpx2.Request` into, and a list of answers the test queues — and the client
fixture, whose handler records the request and answers with the next queued item: an `httpx2.Response`,
or a transport error it raises, which httpx2 hands on with `.request` set. A sequence, such as a 429
and then a 200 for an adapter that retries, is two answers queued in order. A request with no answer
left calls `pytest.fail`, a `BaseException`, so the test reds even under a caller that catches every
exception; `flat-test-entrypoint` rule 6's failing transport is therefore a queued transport error,
never an empty queue. An auth flow handed to the transport logs in through the same stub, so a refresh
test queues its answers in the order the flow sends — the login's token, the 401, the second login's
token, the success — and reads the record back as that sequence, the last request carrying the renewed
credential; the second-rejection test's record ends on the resource request, so the rejection is the
resource's and not a failed login. The maintainer's
sketch had each test write its own handler; queued answers were taken instead so the shared flat
fixture keeps building the client exactly as the process definition does, and each test arranges its
upstream in one line. The happy path pins method and URL from the record (`[request] = ...` in hex, a
list of method and path in flat) and reads the body and headers from the same request. The routing
assertions respx's routes made implicitly are now explicit on the record. No template needs a second
endpoint; where one does, the handler answers by method and path, which `test-principles` rule 2 says.

**`test-principles`, *Intercepting HTTP*, covers both forms; the seven obligations stand.** Rung 2's
example is `httpx2.MockTransport`. Rule 1 stays the obligation — the stub covers every request the
subject makes from before the first one — and says what it takes in each form: a transport stub covers
only the client it is, so the subject is handed that client; a patching library covers only from when
it is entered, so it is active for the whole test and a fixture that issues requests requests it. The
`## Other bindings` bullet naming respx among the patching libraries points at that clause. Rule 2 pins
every request's method and URL from the stub's record, on each call's happy path and on any sequence,
and a stub serving several endpoints either answers each by method and path or answers in queued order
the test pins. Rule 3 asserts the request reached the stub and keeps its sentence against requiring
every queued answer or route to be used. `flat-test-service-client` rule 6 points at the record instead
of `assert_all_called=False`. Rules 4 and 5 read the stub's record, and `CONVENTIONS.md`'s index line
for `test-principles` says so.

Checked by laying each template verbatim beside minimal `myapp` stand-ins (the adapter and client
templates copied from `hex-capability-adapter` and `flat-layered`) and running pytest 9.1.1 under
`python -I` with httpx2 2.13.1, `-p no:pytest_httpx2 -p no:respx`, warnings as errors: hex 7 passed,
flat 11 passed (the entrypoint test's store replaced by an in-memory stand-in, Postgres being out of
reach; its stub lines ran as written). A refresh tree — the flat conftest with an `httpx2.Auth` flow
written to `flat-layered`'s description handed to the transport — passed three tests: a renewal read
back as token, resource, token, resource with the second token sent, a second rejection ending on the
resource request, and a failed login, each translated. An unqueued request under a test that catches
`Exception` still failed. Ten mutations each turned a test red — wrong path, wrong method, wrong body,
a masked credential, the transport arm dropped in each family, an extra request, a client swallowing
every exception, and a second run with no second answer. `mypy --strict` passed on all three trees.

**The binding stays httpx2, and takes a floor.** Starlette 1.7.0's `starlette.testclient` imports
httpx2 and falls back to httpx with `StarletteDeprecationWarning: Using httpx with
starlette.testclient is deprecated; install httpx2 instead`, so the in-process test client is moving
to the same library. `flat-project-setup`'s client-over-HTTP row (and its HTTP-trigger row's test
client) and `hex-project-setup`'s HTTP adapter and HTTP test client now read `httpx2>=2`, the reason beside it as
`python-toolchain` rule 9 asks: 2.0.0 is the first release carrying the client API, and the only earlier
one is an empty 0.0.0 placeholder. D176 wrote none because no resolver picks 0.0.0 unconstrained; the
maintainer chose to state the boundary rather than rely on that. Both setup skills drop `respx` and
`pytest-httpx2`, and `CLAUDE.md`'s import-checker install list drops them, since no template imports
either. A project already on respx keeps it: one bullet in each test skill's `## Other bindings`, and
the httpx-predecessor bullets now say `httpx.MockTransport` is the same stub under the old import, with
aiohttp keeping `aioresponses`.

**Reverse by:** from the parent of the commit that added this entry, reverting it; the D176 marker goes
with it.

### D182 — The outbox relay's obligations are `at-least-once-delivery` rule 6
Taken by the maintainer (2026-10-14), after an outcome experiment on whether a skill for distributed
patterns — a transactional outbox and the like — was worth writing. Nine headless Opus runs (2026-10-13,
user settings excluded, the checkout's plugins loaded with `--plugin-dir`, write-only tools) took three
two-sentence prompts — a REST service whose new orders other services learn of from a topic, a queue
consumer that stores each payment and publishes an event, a poller that sends a webhook per new row —
twice with the catalogue and once without. All nine recorded the effect in the write's own transaction
and relayed it at least once under a stable id; none wrote to the store and published in two steps. The
runs without the catalogue were as correct and only less structured (one wrote a single 300-line
module). So no patterns skill is written: a defect becomes a rule, and none was seen. Three of the four
flat runs with the catalogue read `hex-persistence`'s `UNIT_OF_WORK.md` for what the relay owes, which is
D145's condition for a universal owner, and a project with only `pyhouse-flat` installed, its reviewer
included, could not reach those obligations at all.

They move to `at-least-once-delivery` as rule 6 — the sending side of the guarantee the skill already
binds, whose rules 1, 3 and 4 the relay mirrors (marked delivered only after the receiver's
acknowledgement, the same id on every attempt, no order unless a key is held back). `exception-catalog`
owns only the decision that the effect is recorded with the write, and its description fires on error
classes, never at relay time; `persistence` was refused because a relay is the scope that stops a
failure, which its data-access rules forbid. A four-lens review corrected the first draft: the
receiver is whoever the relay hands the effect to, a broker's confirmation or an endpoint's success,
awaited; the id travels as the receiver's idempotency key wherever it accepts one, and where it accepts
none a redelivery may repeat the effect (an obligation of idempotency on a third party nobody controls
was the D145 wording's hex assumption); the hard stop for publishing straight after a write keeps
`exception-catalog`'s second answer, an operation idempotent under redelivery failing whole; the stop
for a source keeping no delivery state names rules 1–5, so a relay reading its own outbox table is not
sent away. The neighbour line cites `persistence` rule 2 and drops `UNIT_OF_WORK.md` as an example,
which would send a flat service to a hex unit-of-work protocol. Not added, each for want of a defect in
the runs: a bound on a relay's attempts (the webhook runs bounded theirs; the broker runs rightly did
not, since a bound would dead-letter events through an outage), a wider trigger phrase for an agent
about to publish after a write (every run reached the skill), a pointer under `hex-application`'s
create template, and a rerun of a poller finding its row already written. `UNIT_OF_WORK.md` keeps the
unit of work and points at rule 6; `hex-persistence`, `hex-application`, `hex-architecture`,
`exception-catalog`, both indexes, the ownership row and the top-level `README.md` follow.

**Reverse by:** from the parent of the commit that added this entry, reverting it, which restores the
relay paragraph to `UNIT_OF_WORK.md` and the skill's routing of the sending side away, and drops the
D145 and D175 markers.

### D183 — A fifth plugin, `pyhouse`, installs the catalogue and sets a repository up in one command
**That the command does not write the skill-listing budget reversed by D205.**
Taken by the maintainer (2026-11-02). Adopting the catalogue took five install commands and five
commands in the session — `/init`, `/choose-architecture`, both adopt commands and the hook — and the
plugins lean on each other past their declared dependencies: `/choose-architecture` routes to either
family, the families route to each other, the reviewer reads commit messages only with `pyhouse-git`,
and `/release` cites `python-versioning`. So the top-level `README.md` now recommends installing every
plugin, and the maintainer asked for one command that sets everything up.

The command cannot live in either existing side. D158 put one adopt command in each of
`pyhouse-universal` and `pyhouse-git` because the first must install alone and the second depends on
nothing; a `/pyhouse-universal:setup` driving the git commands would have made universal the owner of
git's setup, and installing would still have taken five commands. A plugin above both keeps D158
intact: `pyhouse` depends on all four, nothing depends on it, it holds no skill and no rule, and its
one command, `/pyhouse:setup`, runs the other plugins' commands in order — never restating their
steps, so each stays runnable alone and remains the only place its rule is written. It asks
nothing the adopt commands already ask: the family comes from the argument or one question, the
branching values from `/pyhouse-git:adopt`'s own confirmation.

`/pyhouse:setup` does not write `skillListingBudgetFraction`, for D178's reason: which skill loads did
not depend on it. The `README.md` setup section said the setting is what makes the unlisted skills
fire; it now says it is optional and why. Not measured: whether one command invoking four others in a
fresh project completes without the person re-running any of them.

**Reverse by:** from the parent of the commit that added this entry, reverting it — the plugin
directory, its marketplace entry, and the five-plugin wording in `CLAUDE.md`, `kickoff.md`, both
indexes and `README.md` go with it.

### D184 — A commit body wraps at 72 characters by rule, and the hook does not check it
Taken by the maintainer (2026-11-03). `git-commit-message` limited the subject and nothing else, so a
body written as one line per paragraph — 282 and 272 characters in the case that raised it — passed
the rule. Git never wraps a message: `git log` prints each line as written, indented four columns, so
such a body overflows every terminal, graph view and emailed patch that shows it. Rule 7 now wraps the
body, and a footer written as prose such as `BREAKING CHANGE:`, at 72 — a width of its own rather
than the subject's, so a repository on 50/72 does not wrap bodies at 50. A tool's configuration, or a
history whose bodies consistently run to another width or are plainly never wrapped, wins; a mixed
history settles nothing and 72 holds, since otherwise each session guesses differently. Exempt is what
wrapping cannot shorten: a URL, path or identifier on its own line, indented code or output, a one-line
trailer such as `Refs:`. A wrapped footer's continuation never opens with a word and a colon, which a
Conventional Commits parser reads as the next footer. Under a squash the body that lands wraps the
same way, whichever the forge makes it — the request's description, or the squash message as merged.
The skill's own `BREAKING CHANGE` example, wrapped at 79, is rewrapped to 72, and `/commit` now reads
the history's line width with the rest of its practice.

**Not enforced by the hook.** A first version added a `pyhouse.commit.maxBody` check to `commit-msg`;
review found the shell's notion of a trailer and the rule's disagreeing on both sides — a long `Refs:`
line refused when it shared a paragraph with a `BREAKING CHANGE:` footer, a long `BREAKING-CHANGE:`
footer accepted, a prose last paragraph opening `Note: ` accepted as git itself reads it — and a hard
default contradicting a history that never wrapped. A writer reading the rule tells those cases apart;
a pattern match does not, and a hook that refuses what the rule allows teaches `--no-verify`. The
hook's checks are unchanged, and `/install-commit-hook` names body width among what it does not
cover.

**Reverse by:** removing the wrapping sentences from rule 7, the line width from `/commit` step 4 and
the body-width bullet from `/install-commit-hook`, and restoring the template's two-line footer. To
enforce it instead, add the check to the hook with trailers judged line by line in the closing
paragraph, `BREAKING[ -]CHANGE` read as prose, and a numeric setting where `0` turns it off.

### D185 — `/review-skills` verifies every finding and rechecks once, on the fix diff
Taken by the maintainer (2026-11-03). A find-and-fix loop whose only stop is a round with no findings
does not converge: a critic agent left running overnight on design documents ran sixteen rounds, and
about three quarters of its late findings were about the text the previous round had just written. The
catalogue's own review had shown the milder form: the full review of 2026-10-11
returned 114 findings, and a later adversarial pass refuted 25 of them, most because the lenses never
read `DECISIONS.md` and proposed undoing recorded decisions.

So a review now ends with one verifier — a `catalogue-reviewer` in verify mode — that tries to refute
each finding against the current files and `DECISIONS.md`, and the lenses read the decisions about every
skill they review. A finding carries a severity decided by its evidence, `Important` or `Nit`, and is
marked pre-existing when the change did not touch its line, so it does not hold the change up. A change
that alters no obligation runs lens 4 only. After the findings are applied, `recheck` verifies only the
fix diff, once; what remains goes to the maintainer, never into another round. The outcome line goes in
the merge commit body, so the review's cost and yield can be counted.

One verifier, not a vote: whether a single verifier is enough has not been measured, and a second one is
added only if a recheck shows confirmed findings the maintainer then rejects.

**Reverse by:** from the parent of the commit that added this entry, reverting it — `review-skills.md`,
`catalogue-reviewer.md`, the finding fields and *Verifying a finding* in `QUESTIONS.md`, and the three
review bullets in `CLAUDE.md` and the sentence in `kickoff.md` go with it.

### D186 — A defect's escape is closed by a rule where it escaped: a foreign column's type, a fix's failing test, a fix's account
**The fix's account narrowed by D279**: only where no test can reach the defect.
Taken by the maintainer (2026-11-04). In an adopted repository, agents implemented and accepted
changes over several weeks, and the defects that reached review afterwards escaped in three repeated
ways, none of which the catalogue named. A column read from a schema another program owns was declared
with the type the reading code expected rather than the owner's: the owner kept a closed set as a
database enum, the declaration said text, the suite built its schema from that declaration and passed,
and the query failed only against the real store. Defects found in review were fixed with no test, or
with one written after the fix that passed either way, and came back. And the messages of those fixes
said what changed but never which check the defect had got past, so nothing showed which check to
strengthen.

So each became a rule in the skill that owns the concern, stated without the mechanism. `persistence`
rule 23: a column from a schema this program does not own takes the owner's type, read from the owner's
schema, never inferred; `test-principles` *Datastore contract* rule 8 builds the test schema with those
types. `test-principles` *A defect's test*: a fix to behaviour a test can observe starts with a test that
fails on the code before the fix, on the defect's own symptom; where no test in the suite can reach the
defect, the fix's commit message names the check that would have caught it, never a code comment or a
skipped test. `git-commit-message` rule 5: where a test or a review should have caught the defect a fix
corrects, its body names which one did not reach it.

The last two meet across the `pyhouse-git` boundary, and are not a fifth rule stated on both sides:
`test-principles` points at `git-commit-message` "where installed" for where the account goes, and
states only the testing obligation itself. A fix that a test or review could
not have been expected to catch — a typo, a docstring — still takes no body.

**Reverse by:** from the parent of the commits that added this entry, reverting them — rule 23 and its
row and schema-table wording in `persistence`, *A defect's test*, the rule 8 wording, the description
clause and the two index lines in `test-principles`, and the last sentence of `git-commit-message` rule 5.

### D187 — A change is reviewed for what it breaks by `/change-review`, whose findings stand on a scenario rather than a rule
**That a finding cites the skill whose obligation it breaks ended by D268.**
**That it ships in `pyhouse-universal` ended by D226.**
**That `/pyhouse-universal:code-review` stays an audit run on request ended by D200.**
Taken by the maintainer (2026-11-04). Revisits D53 in one respect: D53 and `CLAUDE.md` held that a review
artifact states none of its own criteria, and `/pyhouse-universal:code-review` hunts no bugs. That left
nothing in the catalogue that looks for what a change breaks, and the built-in review did not fill the
gap. Calibrated on an adopted repository — six defects in five branches' diffs that shipped and were fixed after
landing, and two branches with none — the built-in review caught one
of the six, returned nine or ten findings on every diff including the clean ones, and cost about 2.8% of
a five-hour subscription window per run.

So a second review ships in `pyhouse-universal`: `/pyhouse-universal:change-review` over a new
`change-reviewer` subagent. One find pass reads the diff once and answers three lenses — contracts other
code relies on (every consumer of a changed surface, values that must agree across files, every path to
the same outcome, what the change makes reachable), failure paths (what a call on input the program does
not control can raise and who catches it, a handler's exception set, a cleanup that masks the original
error, containment of one bad unit, bounds, repeats) and tests (whether they would catch the change being
wrong, cited to `test-principles`). One fresh verify pass tries to refute every finding, sets its
severity, marks it pre-existing, and classifies each edit to an existing test as form or meaning. One
`recheck` on the fix diff, never a second. The outcome line goes in the merge commit body, as D185 does
for this repository's own review. Two passes rather than one per lens, because each pass rereads the
diff and the cost of a review is what decides whether it is run at all.

What D53 kept is kept. The lens questions say where to look, not what code must be; **a finding stands on
its scenario** — concrete inputs or state, the path through the changed code and the wrong result — and a
finding without one is dropped. Where an installed skill states the obligation the scenario breaks, the
finding cites it, loading that one skill; the review never sweeps a skill for things to report, which
remains `/pyhouse-universal:code-review`'s job. That command is unchanged and stays an audit run on
request, not a gate on every change: on the same diffs it found no defect, and much of what it did report
— message shape, suppressions, layering — a commit hook, the linter and the architecture test already
check for free.

On the same seven diffs, one run each, `/change-review` caught three of the six (both copies of one
failure class among them), reported one or two findings per diff, and on one of the two clean branches
found a real, still unfixed defect of the same class. It cost about 3% of the window per run, more on the
largest diff, which read about seventy files in full. The lens questions were derived from the same
defects they were calibrated on, so only reviews of later changes measure it out of sample.

**Reverse by:** deleting `agents/change-reviewer.md` and `commands/change-review.md` from
`pyhouse-universal`, and reverting the review paragraphs and the layout entries in `CLAUDE.md`, the
review section and the plugin row in `README.md`, the packaging rows, the copy note and the review
paragraph in `CONVENTIONS.md` and `skills/README.md`, the manifest description, the sentence in
`.claude/commands/kickoff.md`, and the pointers in `code-review.md` and `pyhouse-reviewer`'s description. D53 then holds unrevised.

### D188 — A sixth plugin, `pyhouse-delivery`, and the spec a change is implemented from
**That it depends on `pyhouse-universal` ended by D226.**
**Its criteria ended by D192.**
Taken by the maintainer (2026-11-04). In an adopted repository whose changes were implemented by agents
from written specs, the specs failed in two ways no style rule reaches. They grew to hundreds of lines,
because their contracts section carried the exact names and types of functions inside one component —
a second copy of the code — and the specs were edited a hundred times on implementation branches as
the code moved away from them. And their acceptance criteria were wrong more often than the code: in 17 of 21
specs a criterion contradicted a recorded decision, assumed behaviour a real external system did not
have, assumed a state the test environment was not in, or could not pass in the order written —
criteria written in minutes and never run until implementation, then weakened on the branch to match
what was built.

How a change is specified, and in later steps implemented and accepted, is delivery, not house style,
so it ships in its own plugin with the `delivery-` prefix rather than in `pyhouse-universal`: a project
that wants only the style rules does not get a pipeline with them. `pyhouse-delivery` depends on
`pyhouse-universal`, like a family plugin, and on nothing else; it names `pyhouse-git` only as an
example, so the rule that no skill plugin depends on `pyhouse-git` holds. `pyhouse` depends on it, so
one install still brings the whole catalogue; `/pyhouse:setup` gains nothing until the plugin has a
setup command of its own. The plugin is laid down whole now, with its first skill, rather than after
its last, because a skill in a plugin no marketplace lists cannot be installed to try.

`delivery-spec` owns the rules: the sections of a spec and which exist only where the project has
them; a fix in a short form whose failing test is `test-principles`' *A defect's test*; contracts
limited to what other code depends on, so internal names are left to the implementation; the sign that
one spec is several — it needs cutting into parts done one after another; a criterion as an action and
the result it must produce, run in the environment the project names; the start and logs criteria only
where the project runs as a process, and a call of its public surface for a library; and every
criterion checked while the spec is written — against decisions by reading, against a real external
system by a real request, preparation by running it, names not yet built against the contracts, and a
criterion on code that already runs by seeing today's result — with the spec ready only once all pass,
and its criteria changed after that only with the person's consent. `/pyhouse-delivery:spec` drives
the writing and the checks with the person and states none of those rules, as D53 places procedure;
it holds its own loop's ceiling — the corrected criteria are checked once more, and what still fails
goes to the person. Until a project records where its specs live and which environment its criteria
run in, the command asks, and writes neither into `CLAUDE.md`.

`CONVENTIONS.md` had put use-case authoring outside the catalogue. Delivery is now inside it; what stays
out is why a design was chosen, which is a project's own decision record and which a spec points at.

**Reverse by:** deleting `plugins/pyhouse-delivery/` and its entry in `marketplace.json`, the dependency
in `plugins/pyhouse/.claude-plugin/plugin.json`, and reverting the plugin and count lines in
`CLAUDE.md`, both READMEs, `CONVENTIONS.md` (index, packaging, out of scope), `meta-skill-author`'s
prefix table and `.claude/commands/kickoff.md`.

### D189 — The spec command's waits hold when the skill runs alone, and contracts get a test
**Rule 11's consent moved to `delivery-change-contract` rule 9 by D193.**
Taken by the maintainer (2026-11-04), from a first run of `/pyhouse-delivery:spec` on a new service in
an adopted repository. The person typed the skill's own name from the `/` menu instead of the command,
and every step only the command held was skipped: the draft was marked ready without the person seeing
it, a failing criterion was corrected without their agreement. Run again through the command, those
steps held, but in both runs the agent wrote to the environment the criteria run in without asking —
it judged a local test environment not to be anyone else's — and "showed" a diff the person asked for
only in a tool's output, which the person never sees. And in both runs about half of **Contracts** was
internal — the steps inside one activity, a function in a shared package only that service calls —
and **Where the code goes** listed files and classes, copied from the project's earlier specs.

So `delivery-spec` is hidden from the `/` menu with `user-invocable: false`, and `meta-skill-author`
stops listing that field as deliberately unused: it is valid on a skill a command walks the person
through, where invoked by hand the skill would do the work without them. Claude Code was checked to
refuse a hand invocation of the hidden skill while the model still lists and loads it. Because it
still loads automatically, a gate the person must pass is a rule of the skill, never of the command
alone: rule 11 now runs a check that writes, costs money or calls a real external system only once
the person agrees, and rule 8 no longer lets the agent decide an environment is not shared. The
command points at rule 11, and says that showing is done in the reply.

Rule 4 gains its test — would anything outside the implementing component break if the name or shape
changed — and names the two internals the runs carried. **Where the code goes** names packages and
layers, never files. The template preamble says earlier specs set how headings are worded, never which
sections exist, and rule 4 that an earlier spec naming internals is no precedent.

**Reverse by:** removing `user-invocable: false` from `delivery-spec`, restoring the field to
"deliberately not used" in `meta-skill-author` (frontmatter block, its bullet, the publishing caveat)
and `skills/README.md`; dropping the consent sentence from rule 11 and restoring rule 8's "an
environment others share", with the command's step 4 stating the ask again; and dropping the rule-4
test, the **Where the code goes** clause and the preamble's sentence on earlier specs.

### D190 — A ready spec is implemented by step agents whose every edit outside the change is caught by a diff
**Declarations, the skeleton, the test writer, acceptance and the prover ended by D192.**
Taken by the maintainer (2026-11-04). In an adopted repository whose specs were implemented by an
implementer agent and a separate tester, the edits that mattered were not forbidden ones but silent
ones. The implementer edited the tester's tests in 17 of 20 specs, so an edit stopped being a signal,
and the few that changed what a test asserted hid among the routine ones; some were folded into the
tester's own commits, where the history no longer shows them. Criteria and specs were changed on the
branch, mostly with the person's consent but not always. A rule against such edits would not have held:
they went through shell commands, which no per-path tool restriction sees. The tester, given a spec
that named no internal names, stopped to ask for them in 14 specs. And acceptance answered "met" on
substituted or empty runs, and was told to ignore what no criterion asked about — so it discarded a real
defect it saw.

So `pyhouse-delivery` gains `delivery-change-contract`, which owns three modes for what an
implementation touches — free, declared, frozen — and which artifact takes which; a declaration's form;
two base commits, the spec's as it reads ready and the tests' as written before the code, with the
repository's guarding checks measured from where the branch left its mainline; and an edit caught by
recomputing those diffs rather than forbidden. A base commit stays as written until the change has been
measured from it — later curation of the branch is the repository's. Whether a test edit weakened what
it asserts is not the editor's call; `change-reviewer` classifies each edit as form, meaning or
corrected (D187). It did so only for tests older than the change, and the tests written before the code
are new files from the mainline, so `/pyhouse-universal:change-review` gains `--tests-at <ref>`: tests
present at that commit are classified as existing ones. It is worded for any change whose tests were
committed before its code, so the universal plugin names nothing of delivery's.

`/pyhouse-delivery:implement` runs the steps and states none of those rules: for a spec with contracts, a
skeleton laying them and the internal names with no new behaviour, so a tester has names to test — an
existing name whose contract changes keeps its body; tests before the code — by `delivery-tester` only
where the spec has contracts, by the implementer otherwise, and for a fix the failing test
`test-principles` asks for — each seen failing on an assertion, the not-implemented marker or, for a fix,
the symptom; the code by `delivery-implementer`; the project's gate once; the guarded diffs; the change
review (D187); acceptance by `delivery-prover`, which checks a criterion's preconditions before its
action, answers met only with the output, declares a substitute and reports what it saw outside the
criteria, and runs a criterion that writes, costs money or calls a real external system only once the
person agreed — `delivery-spec` rule 11, widened from checking a spec to running its criteria, since a
gate the person must pass is a skill's rule (D189); and one round of fixes on the important findings and
the failed criteria, rechecked once. It holds its loop's ceiling itself, as D188 placed the spec
command's. The prover runs for every project: where the project is a library its criteria are calls of
the public surface, and there is no environment to check. Until a project records its guarded paths, gate
command and environment, the command asks once and writes nothing into the instructions file — writing
them is the adopt step of the next build.

The merge commit's body it hands over carries the answers to the findings, the acceptance table and the
declarations. The skills each agent loaded go to the person in the reply, never into the commit: a line
saying what instructions produced a change is the line `git-commit-message` rule 8 keeps out of history.
The command lands nothing.

**Reverse by:** deleting `skills/delivery-change-contract/`, `commands/implement.md` and `agents/` from
`pyhouse-delivery`, the neighbour line, the hard stop's route and rule 11's acceptance clause in
`delivery-spec`, `--tests-at` in `change-review` and its line in `change-reviewer`'s lens 3, and
reverting the manifest description and keywords, the counts and delivery lines in `CLAUDE.md`, both
READMEs and `CONVENTIONS.md` (index, packaging), the sentence in `.claude/commands/kickoff.md`, and
restoring backlog item 85.

### D191 — A criterion is a test written before the code by default; the stand keeps a fixed block and what no test can show
**The criteria, acceptance, the prover and the test writer ended by D192; the gate run by the
command by D194.**
Taken by the maintainer (2026-11-07), from nine changes implemented through `/pyhouse-delivery:implement`
in an adopted repository. Four of the nine had a criterion fail through its own fault, not the code's:
the stand criteria were commands, and the commands were what was wrong — a schema-dump comparison that
a tool's random per-dump key broke, while the property it stood for held. The stand found a defect of
the code once in nine, and only at real volumes. A ceiling the project set on acceptance time had cut
the criteria themselves, not the time to check them. The full gate ran up to seven times in one
implementation, because every agent ran it at every turn; and the person was asked separately for
consent, for their steps and whether the stand was free, sometimes while the review still ran. A step
the person had to take was handed over as a list of lines to add to files the agent may not read; the
lines never went in, and every service then failed at start on the shared stand. Where a session wrote
an idempotent script for the same kind of step, it held first time.

So D188's criterion — an action and its result, run in the environment — becomes one of two kinds. A
**test criterion** is the default: a property, as the result a test asserts, whose test is committed
before the code and which is met when that test passes on the change's last commit with what it
asserts unchanged since. The independence D190 rests on is kept by who writes it: for a feature,
`delivery-tester` now runs whether or not the spec has contracts — a skeleton precedes it in every
feature — and writes the criteria's tests with the rest, saying which test answers which criterion; for
a fix, the regression test written before the fix is the criterion's test. `delivery-prover` runs that
test and reads its diff from the tests' base itself, since the review names only the edits it finds
to change meaning: an edit that loosens an assertion, deletes a case or changes an expected value fails
the criterion unless the person agreed. A **stand
criterion** carries its reason — behaviour at real volumes, a real external system, rollout and
configuration, and what no test asserts on, such as a log line, which `test-principles` keeps out of
tests — and a criterion with none is a test criterion. Where the project runs as a process, a
feature also carries a fixed stand block that asks for no reason, its start, its main path on real
input and the logs criterion, because the block is there for what nobody foresaw; the gain sought is
the criteria's accuracy, not less time on the stand. A process that runs to completion has its start
and main path as one run, so a job is not run twice; after a fix that changed code the stand runs, the
block runs again. A library has test criteria only. The default level
of a criterion's test is `test-principles`', not a real-database integration test.

The full gate runs at two fixed points of `/implement` — after the code, and once after the round of
fixes — and the agents run only the tests they wrote or touched. A failure in a full run is a defect,
never a flaky test to rerun: one order-dependent fixture passed alone and failed in the gate. A failure
after the code no longer goes straight back to the implementer: it joins the round of fixes, whose own
full run is the last. A gate scoped to the members a change touched was considered and not built: in
the repository it was measured on, one core library is a dependency of thirteen of fourteen members and
was touched by eight of nine changes, so the affected set was everything.

The person is asked once, after the review and before acceptance — consent, their steps and whether the
environment is free — and not again in the fix round unless something changed. A step that edits what
an agent may not read is handed over as a script the agent writes, adding only what is missing,
printing names and never values, safe to run twice (`delivery-spec` rule 8); and the prover checks
what the person prepared, where it can without reading a secret, before anything it runs writes to the
environment, or else starts one component first. Backlog items 90, 96 and 97 close here.

Running several implementations at once (backlog 86) is dropped: the bottleneck was the person's
attention and the one shared stand, not the agents' speed. One implementation runs at a time, while the
next change's spec is written beside it; `/orchestrate` and a runner return only if that proves too
slow. D190's "the adopt step of the next build" therefore has no build to belong to.

**Reverse by:** restoring rules 6, 7, 8, 9 and 11 and both acceptance templates of `delivery-spec`, and
its description; restoring `delivery-tester` to specs with contracts and `delivery-implementer`'s gate
and feature-without-contracts test lines; restoring `delivery-prover`'s single criterion procedure;
restoring the descriptions of `delivery-implementer`, `delivery-tester`, `delivery-prover` and
`/pyhouse-delivery:implement`; restoring steps 3–9 and the acceptance line of that command; reverting
the manifest description and the delivery lines in `CLAUDE.md`, both READMEs and `CONVENTIONS.md`;
restoring backlog items 86, 89, 90, 96 and 97, and item 93's last sentence.

### D192 — `pyhouse-delivery` is simplified to what its runs show earns its cost; the backlog it grew is closed
Taken by the maintainer (2026-11-10), after seventeen changes implemented through
`/pyhouse-delivery:implement` in an adopted repository, when each run had added proposals faster than
any was decided — the pattern two earlier attempts at an agent pipeline had ended on. What each step
caught and cost was counted over all seventeen. Writing the spec caught its defects; the review's find
run caught eight findings on features at one to six minutes; the gate caught one defect. Nothing after
the spec caught anything on the eight fixes. Acceptance on the stand caught one defect of the code in
about twelve runs and five defects of its own criteria, and caused the person's longest waits; its test
criteria and its section on what lay outside them caught nothing. The verify run refuted none of the
thirteen calibration findings and none in any run. No declaration was ever missing, and some thirty on
one change repeated its diff. The test writer's three catches in nine features were each a test it could
not write from the spec, not a test failing on the code; the skeleton existed only to serve it.
Published practice agreed: a review loop without a cap does not converge, rules added after each run
cost on every run, and a chain of dependent steps that fits one context does not pay for several agents.

So the pipeline keeps the spec, tests written before the code, the gate, one review pass and one round
of fixes, and drops acceptance, the prover, the test writer, the skeleton step, declarations and the
verify run (backlog 104). The implementer checks its own work and shows each command's output; where a
change is seen only in a running process, it starts the fewest services that show it and stops them,
and touches nothing others use without consent. The spec's goal and scope stay frozen; its wording does
not. Fixup folding stays, onto the branch's own base (backlog 99). One path serves a fix and a feature.

Backlog items 89, 91, 92, 93, 94, 95, 96, 101, 102 and 103 close here: each either served a step that
goes or was seen once and cost nothing a rule would have saved. 98, 99 and 100 are agreed; 87 waits for
defects found after landing; 88 is measured on the specs that judge 104.

**Reverse by:** restoring backlog items 87, 89, 91–96 and 98–103 to their text at `518d675`, and
removing item 104.

### D193 — Building the simplified delivery: where the rules that lost their step now live
Taken by the maintainer (2026-11-11), applying backlog 104 (D192) together with 98, 99 and 100, on the
findings of a four-lens review and its verifier. Removing acceptance, the prover and declarations took
away the steps that had carried five rules without saying so; each is now stated where it is read.

- **A person's step has a section of its own.** `delivery-spec` keeps rule 8's step as a command or a
  script, and with no criteria to hold it the spec gains an optional **Steps for the person**, each
  marked before or after landing; the merge body lists every one not yet done, so a step before landing
  is not lost when no live check runs.
- **A fix freezes its symptom.** A fix has no goal, scope or contracts, so its **Symptom** is what stays
  frozen, and a cause found wrong goes back to the person, since it implies a different fix. The scope's
  **Code** line says where the work is expected, not a limit: code elsewhere is free unless it changes a
  contract.
- **What others use is a rule of `delivery-change-contract`.** Consent before touching an environment
  others use, a shared service or a secret, naming everything the command starts, stops or recreates
  (backlog 100), was the prover's and `delivery-spec` rule 11's; it becomes rule 9 there, because a gate
  the person must pass is a skill's rule, never the command's alone (D189).
- **A weakened test is a stop, not a finding.** A meaning edit to a test after its base goes to the
  person with the diff; sent to the fix round, its own author could answer it "wrong" and land it.
- **The fix round takes only what the change caused.** A pre-existing finding goes to the merge body as
  open, since fixing it touches what the spec's scope leaves alone; each fix is committed as a fixup of
  the commit it corrects where the repository folds them, folded only after the recheck.
- **The fold's obligation is `git-branching` rule 4's**, not only its spelling: a fold keeps the point
  the branch left from, a changed tree has the checks run again, and bringing the mainline in is the
  merge's job (backlog 99).

**Reverse by:** removing **Steps for the person** from both templates and the merge body's line for it,
`delivery-change-contract` rule 9, the stop in `/pyhouse-delivery:implement` step 5 and the fixup sentence
in `delivery-implementer`'s fix step.

### D194 — The implementer runs the gate and the live check itself
Taken by the maintainer (2026-11-11), correcting how D192 was built. D192 has the implementer check its
own work; 0.4.0 still had the command run the gate at fixed points, and the live check started a fresh
agent in a step of its own — the prover under another name, with none of the context the code was
written in. Now `build` ends only once its own gate run passes and, where the change shows only in a
running process, its own live check has seen it working; `fix` checks again the same way. An agent that
returns a question is continued with the answer rather than started afresh, so a consent asked midway
costs no context. The command keeps the branch and bases, the diff of what is frozen, the review, the
person's questions and the hand-over. The bound the command's second gate run used to give now sits in
the agent: a third full run still failing within one step ends it, its output going to the person, and
the live check takes the same count — both earlier pipelines died on loops with no bound. A failure the
change did not cause, found by rerunning only the failing tests on the branch's base, or one the
environment causes, is returned rather than fixed.

**Reverse by:** restoring `delivery-implementer`'s `check` step, the command's live-check step and its
gate runs at steps 4 and 7, and its *Where this runs* paragraph, as of `v0.31.0`, with the descriptions
of both, the manifest description and `README.md`'s delivery row and *Implementing a spec*.

### D195 — The simplified delivery stays
Taken by the maintainer (2026-11-12), closing backlog 104 (D192) on fourteen specs implemented with
`pyhouse-delivery` 0.4.1 in two adopted repositories, five of them in the one the earlier pipeline was
measured on. No threshold set before the first spec was crossed in a way that brings a step back. The
review found eight Important findings and none was answered wrong: seven were fixed, and one was kept by
the person as a risk, not refuted — so verify does not return. No test was written to fit the code: every
edit after the tests' base was a form edit, or a correction the spec's own change of behaviour asked for.
No defect found after landing would have been caught by acceptance on the stand; one was found by a live
check, the step that replaced it. A feature took 24 to 64 minutes to hand-over in the repository it was
measured on, where the largest features had taken about two hours before.

Where a threshold was crossed, the cause was not a step of the pipeline. Two specs waited on the person
more than twice, for consent and credentials for the live check, and for leave to add a decision record;
those are backlog 105 and 106. One spec ran the full gate six times, on pins of incidental artifacts,
once in fourteen. The share of the window was never measured: no session took `/usage`, so backlog 88
stays unmeasured rather than measured on these specs.

**Reverse by:** restoring backlog item 104 as of `3a7ac07`.

### D196 — No catalogue rules on performance until a review finds them
Taken by the maintainer (2026-11-12), closing backlog 55. It placed performance obligations with their
owners — a universal skill on async code and `persistence` — on the condition that the maintainer first
collect concrete findings from the lead's reviews, each to become a rule. None was collected, and the
item has stood since it was agreed with nothing to write from; rules written ahead of a finding would be
the bag of tips it set out to avoid. A performance defect that a review does find is placed then, with
the owner the item named.

**Reverse by:** restoring backlog item 55 as of `d0b8f76`.

### D197 — Consent to a live check is asked once, and a new record is free
Taken by the maintainer (2026-11-13), applying backlog 105 and 106, measured on the fourteen specs that
closed 104 (D195). Consent and credentials for the live check caused most of the person's waits — six
specs, one of them three questions in a row and then a skipped check — and four specs stopped to ask
whether a decision record could be added, the answer always yes.

- **Consent is asked once, before the build.** `/pyhouse-delivery:implement` step 1 works out what the
  live check would touch — by the agent's own measure, the fewest services that show the change — and
  asks in the same message as its other questions; the answer holds for the whole change, and only a
  command beyond it is asked again. The command asks rather than the agent, because asking from inside
  the build is the mid-run wait being removed. `delivery-change-contract` rule 9 states the obligation;
  touching still means writing to, calling or reading a secret from, not only starting.
- **Credentials are found or made, not asked for.** A credential comes from what the project keeps for
  its checks, or is created in an environment the change started; a file of secrets is never read.
  What only the person can do reaches them once, as one script, in step 1's message where it is known
  then.
- **Adding is free, changing is not.** A new decision record and a rule that only makes a guarding check
  stricter are free and read by the review in the diff. A record that supersedes or contradicts one that
  exists changes the old decision and is frozen, as is an exemption added to a check or a rule changed or
  removed. The command and the agent point at the list rather than restating it, and no report line
  declares the additions (D192).

**Reverse by:** restoring `delivery-change-contract` *What is frozen* and rule 9, `/pyhouse-delivery:implement`
step 1 and *Starting the agent*, and `delivery-implementer`'s opening paragraph and live-check paragraph,
as of `0b1e7f9`, and backlog items 105 and 106 as of that commit.

### D198 — `/change-review` is not bounded on a large diff
Taken by the maintainer (2026-11-14), closing backlog 88. It proposed a ceiling on the files a review
reads in full, or reading by lens question rather than by file, because a calibrated review took about
3% of a five-hour window and nearly twice that on a diff of 179 files (D187). The cost seen on the specs
since has been small enough not to be worth a bound, and a bound trades away what the review finds on
exactly the diffs most likely to break something. If a review's cost becomes a problem on real specs, it
is measured with `/usage` then and the item reopened.

**Reverse by:** restoring backlog item 88 as of `9e547cc`.

### D199 — A spec is marked implemented by the change that implements it
Taken by the maintainer (2026-11-14). A spec's status stopped at `ready`, so once several had been
implemented nothing in the specs said which: an adopted repository had kept its own table of specs and
their statuses from before the catalogue, and a greenfield one tried with it had none. `delivery-spec`
rule 11 adds `implemented`, set in a commit of the change itself, so the mainline reads it only once
the change has landed and a spec still `ready` there has not. `/pyhouse-delivery:implement` sets it at
the hand-over, after the review and the round of fixes; a change stopped earlier leaves the spec ready,
and an implemented spec is refused like a draft — a further change to it is a spec of its own.

The status line is the one record of it. An index of specs is a second copy, and a copy kept by hand is
the first thing to go stale, so none is made: the status lines are read for one. Where a project
already keeps an index, its row is written with the spec and moves with the status in the same change,
`/pyhouse-delivery:spec` and `/pyhouse-delivery:implement` committing it with the spec. The status is
not frozen (`delivery-change-contract` freezes the sections rule 10 names), and it is set after the
diffs of what is frozen are taken.

**Reverse by:** restoring `delivery-spec` rule 11 and its description, `/pyhouse-delivery:spec` steps 3
and 5, `/pyhouse-delivery:implement` steps 1, 2 and 7 and its description, the pyhouse-delivery
manifest's description and the three index lines as of `9d55e49`.

### D200 — The conformance audit is removed: `/pyhouse-universal:code-review` and `pyhouse-reviewer`
Taken by the maintainer (2026-11-16). Reverses D53, which made the reviewer a command over a subagent,
and with it D56, which recorded what that reviewer could not check, D57, which named its command, and
D69, which had it read commit messages for their meaning; and ends the part of D187 that left
conformance to `/pyhouse-universal:code-review` as an audit run on request.

Nothing ran it. In an adopted repository's transcripts it ran nine times, all on one day, from that
repository's own implementation command, which stopped calling it the next day: together with a second
verifier it kept finding more, and implementation looped through rounds of fixes. In the month since,
no session called the command, and no step of `pyhouse-delivery` calls it — by D187's own reasoning,
since a review that is not a gate is run only when someone remembers to.

What it found was not the problem. Of those nine runs' nineteen major findings, eighteen held and were
fixed, and one was false — a container build that "leaked" a secret file an ignore pattern already
excluded — and went into a round of fixes unchecked, since nothing verified a finding. Five of the
nineteen were commit history — red commits, unfolded fixups, a break left unmarked — of which folding
fixups before landing (D193) now holds the second, and the commit hook only a message's shape;
six were tests too weak to catch a wrong change, and two real defects, which `change-reviewer`'s lenses
cover; five were conformance no other check reaches — a container running as root, an undeclared
runtime dependency, work done at import time, two settings prefixes reading each other's variables,
lint thresholds left unwritten. Those nine ran on code written before `pyhouse-delivery` existed.

Before deciding, one run measured it on code written since: the adopted repository's eight merges after
its implementation moved to `pyhouse-delivery` — 32 commits, about 4,200 Python lines added, a
hexagonal service and two libraries — at about 1–1.5% of a five-hour window. It held the code to the
hexagonal skills, `persistence` and `test-principles`, and returned no major finding, no structural
one, and two minor ones that held: a loop over examples inside one parametrised test, twice. The
condition, set before the run, was to keep the audit only if it found structural departures nothing
else catches. It found none. The run did not load `naming`, `python-packaging` or `python-style`, so the
evidence is one run over part of the catalogue, and it says only that the audit is not worth shipping
for what it would catch now.

What is lost: nothing in the catalogue reviews code for a departure from a rule that has no failure
behind it. `change-reviewer` cites a skill only where its scenario breaks the obligation, and the static
architecture test and the linter hold what they hold. A measure of whether implementation keeps to the
skills — the outcome the catalogue is judged by — is now taken by restoring the agent for the occasion,
as the calibration behind D187 did, from a checkout of `v0.33.0` passed with `--plugin-dir`. Nor does
anything now check a commit message's type against its diff once it is written: `/commit` holds that
only as it writes the message, the `commit-msg` hook checks only its shape, and `/release` trusts the
types it reads, so a mistyped commit that lands is caught, if at all, by whoever reads the release.

**Reverse by:** restoring `plugins/pyhouse-universal/agents/pyhouse-reviewer.md` and
`commands/code-review.md` as of `v0.33.0`, and reverting this change's edits to the manifest's
description, `change-reviewer`'s description and opening paragraph, `change-review.md`'s description and
its paths-or-tree step, the plugin row and the copying sentence in `skills/README.md`, the plugin row
and the review paragraph in `CONVENTIONS.md`, the review paragraphs, the commands paragraph and the
layout entry in `CLAUDE.md`, the section, contents link, plugin row and pointers in `README.md`, the
sentence in `.claude/commands/kickoff.md`, and the reversal lines under D53, D56, D57, D69 and D187.

### D201 — The tests' base is red, and the mainline's guarantee is its merges
Taken by the maintainer (2026-11-16), closing backlog 107. In an adopted repository a tests' base
replaced a working list endpoint and its handler with the not-implemented marker, and the next commit
restored them, so one commit reachable from the mainline had a live endpoint broken. The spec had changed
that endpoint's contract: a paging parameter its body read was replaced by another, so the rule that a
changed name keeps today's body could not be kept. It happened in two tests' bases of about thirty.

Proposed instead: the marker only on a name that does not exist yet. Not taken, because the marker is not
what makes that commit red. Every tests' base fails the gate by construction — `delivery-implementer`
build step 3 asks each new test to fail — and a merge commit keeping every commit puts it on the
mainline, reachable through the merge's second parent. With today's body kept, the commit still fails;
and a body written to fit both the old and the new signature is neither behaviour, made only to fail on
an assertion rather than on the marker. Nor was the tests' base folded into the code after the review,
which `delivery-change-contract` rule 7 already permits a repository to do: it costs an automated fold
and the history's record of tests written before the code, to remove a commit no release is cut from.

So the mainline's guarantee, where tests are committed before the code, is that each merge passes —
its first-parent history — and a red tests' base reached through a second parent is the accepted cost;
`git log --first-parent` and `git bisect start --first-parent` read the history the guarantee covers.
The audit D200 removed counted red commits among its findings that held; a tests' base is the one kind
accepted, and the others still go uncaught. A changed name keeps today's body where it can run under the
new signature, and takes the marker where it cannot; a caller the new signature breaks is held to the
same test. `delivery-change-contract` rule 7 now says the base is red by design and that a repository
promising every commit passes folds it. `git-branching`'s template line "`main` always builds and passes"
and `git-commit-message` rule 6 are not reworded: `pyhouse-git` depends on nothing, and a repository
that wants every commit green folds the base under `delivery-change-contract` rule 7.

**Reverse by:** restoring `delivery-implementer` build step 1 to end its changed-name sentence at "keeps
today's body" and removing its caller sentence, removing the last sentence of `delivery-change-contract`
rule 7 and ", or the agent's reason one cannot" in `/pyhouse-delivery:implement` step 3, and restoring
backlog item 107 as of `a676057`.

### D202 — A change to stored rows is a revision of its own, stated in `persistence`
Taken 2026-11-17, closing the data-migration half of backlog 111. `hex-persistence` kept data changes
out of its revision twice — a routing line ("a data-only migration … its own revision file; this skill
covers DDL only") and a hard stop saying the same — with no reason, and `persistence` and
`flat-persistence` said nothing, so a flat service never met the obligation at all. The obligation holds
for any store whose schema is versioned and that two versions of a program use at once, so it is
`persistence`'s, beside the expand-then-contract split it belongs to: rule 19 now says that, where two
versions run at once, a backfill or a correction is a revision of its own, never one that changes the
schema, run once every running version writes the new shape — after the expand, at the latest just
ahead of the contract — because in the expand's revision it misses the rows the old code writes
afterwards, and on a store that applies a revision in one transaction it holds the schema change's lock
for as long as it runs. The table of properties binds it, like the split, only there; a single process
upgrading its store at start still carries the whole change in one revision. Seed data is not named: a
row inserted into a table the same revision creates has neither of the two failures. Running a backfill
in bounded batches rather than one statement over the table stays out under D196.

The review added two sentences the new one exposed. Rule 19 said which release each half lands in, but
not what an agent asked for the whole change delivers, so expand, backfill and contract could be
committed together and applied by one upgrade before the rollout, failing the old replicas' writes: the
change now delivers its first release and names what each later one carries. And rule 20's reversing
downgrade was stated for a schema change only, so a revision changing only rows now reverses what it can
and is otherwise a no-op, never a refusal, since the round trip runs it.

`hex-persistence`'s routing line now only points at rule 19, and its hard stop is deleted: its remedy
was to write this skill's own revision differently, which `persistence` rule 19 now governs, not another
skill (`meta-skill-author` rule 7).

**Reverse by:** removing from `persistence` rule 19 the three sentences that begin "Asked for such a
change whole" and end "blocking the code still serving.", the sentence of rule 20 that begins "A revision
that changes only rows", and " and the data change's own revision" from its properties table; restoring
`hex-persistence`'s routing line and hard stop on a data-only migration as of `cffc47f`; and restoring
backlog item 111's data-migration half as of the same commit.

### D203 — The linter selects six security rules, not the security family
Agreed with the maintainer 2026-11-17, closing the security-lint half of backlog 111. `python-toolchain`
rule 3 kept the selection narrow with no security rule and no decision saying why. Ruff's whole `S`
family, run over the catalogue's 159 python blocks, reported 105 `S101` (an `assert`, in every test) and
4 `S603`/`S607` (a fixed argument list in a test fixture) and nothing true. Taking the family means
either exempting `tests`, which breaks rule 2's parity, or a `noqa` in the templates, which rule 5's
closed list forbids. So the selection names six rules, as it names two from bugbear: `S102` `exec`,
`S307` `eval`, `S301` unpickling, `S506` a YAML load that constructs objects, and `S602` and `S605` a
process started through a shell — `subprocess` with `shell=True`, or `os.system` and `os.popen` — each
a call that runs code or a command from its input, none firing on the catalogue's templates nor on the
maintainer's projects. `S608`, SQL built from a string, was proposed and left out: over the maintainer's
two real projects it reported 46 lines and every one interpolated a trusted constant, a table name, into
SQL text — mostly in tests against a store with no query builder — and rule 5 leaves no way to keep such
a line but to rewrite it. Path traversal, the other item of the list that prompted this, has no rule a
linter can apply.

**Reverse by:** restoring `python-toolchain`'s `select` line, the paragraph naming the codes, rule 3
and the linter bullet under `## Other bindings` as of `95c59c9`, and restoring `.claude/backlog.md` —
item 111, the ECC intro's count and item 112's sentence on 111 — as of the same commit.

### D204 — The proposed backlog is triaged: one change reviewer stays, a new hook first only logs
Taken by the maintainer (2026-11-18), deciding every proposed backlog item at once, each as done, closed
or waiting, so that no proposal stays open without a decision. Item 116, a second `change-reviewer` in
`/implement`'s review step, closes: eight repeated runs on the calibration diffs reached neither of its
known misses (D10 0 of 3, D12 0 of 3), so those are the lens questions' limit, which a repeat does not
reach; the extra findings the repeats did add are unverified; a second finder and a judge would roughly
double the step's cost; and the Claude Code team's own account argues for tuning the one reviewer over
adding a second. One finder stays, as D192 set it, and the known misses go to 118, a project's own
checks. Its seven unverified findings are not checked. Item 120, a new hook that first only logs, folds
into 117, the only hook agreed to ship. Items 108, 109 (option a only), 112, 113, 115, 117, 118 and 119
are agreed, in the order the backlog states; 110 and 114 wait for 108's harness, 121 for a rewrite
through `/implement`, and 87 still for defects found after landing.

**Reverse by:** restoring `.claude/backlog.md` as of `ba09256`.

### D205 — `/pyhouse:setup` raises the skill-listing budget to 0.03
Measured by the maintainer on 2026-11-18 with `/context`, Opus with a 1M-token window, in a session with
all six plugins and the usual built-in and synced skills installed, nine synced skills switched off. At
the default share the skill listing filled its 10k tokens and 32 of the catalogue's 53 skills were
listed by name alone — 19 of 23 `hex-*`, 8 universal, 5 `flat-*` — with `hex-architecture` described and
`hex-persistence` not. At 0.02 every description was listed in 19.4k of 20k tokens, the catalogue's
share about 15.3k; one more skill, or the nine switched-off ones switched back on, would overrun it
again. Its 41,362 characters of skill descriptions cost about 15k tokens with names and formatting, not
the ~10k that four characters a token gives.

D178 found which skill loads did not depend on the budget, and `/pyhouse:setup` therefore wrote nothing
(D183). That finding stands; what changed is the price, 1% or 3% of a 1M-token window, against a
description that can tell two similarly named skills apart — unmeasured, since D178 did not look at what
the agent then wrote. So the command now sets `"skillListingBudgetFraction": 0.03` in the project's
`.claude/settings.json`, committed with the rest of the setup so it reaches every contributor, leaving a
higher value and naming a lower one in `.claude/settings.local.json`. 0.03 over 0.02 for room beside
other plugins' skills. Not the user's own settings: a repository's setup does not write outside the
repository, and reaches only the person who ran it there.

The step is `/pyhouse:setup`'s own, the one step it does not delegate. `pyhouse` holds no rule and
writes nothing another plugin owns, but no other plugin can own this: only the whole catalogue overruns
the budget, and `pyhouse-universal` installed alone does not. The figures in `meta-skill-author`'s
"Length" section were corrected on the same branch. Not measured: whether the listed descriptions change
what the agent writes, which a harness running naive prompts can answer, and a window other than 1M
tokens, where 3% is less.

**Reverse by:** from the parent of the commit that added this entry, reverting it — step 6 of
`setup.md`, the sixth setup step in `README.md`, and the sentence on the command's own step in
`CLAUDE.md` and `kickoff.md` go with it.

### D206 — An agent fixes or reports a hook's refusal and never bypasses it
An agent committing for the person skips no hook. In the hand-over of one spec run in the producer, the
implementer committed with `--no-verify`, so the commit-msg hook never read that message — the one
bypass seen. The hook teaches it: its refusal ends with `Bypass once with --no-verify.`, which the agent
reads, and nothing in `delivery-implementer` or `/pyhouse-git:commit` forbade taking it.
`delivery-change-contract`'s diff from the base cannot see a bypass, since no file changes, and a
malformed type that skipped the hook reaches `/release`, which trusts the types it reads (D200). No harm
came of the one seen: that commit was a fixup, which the hook skips anyway (D65), and the gate ran the
linter again.

So `delivery-implementer`'s never-list and `/pyhouse-git:commit`'s commit step each gain the same
obligation: a hook's refusal is fixed and the commit made again, or reported with its output, never
skipped by `--no-verify` or a hooks path pointed elsewhere. The hook's own text keeps the bypass: D65
put it there for the person, since a hook that cannot be bypassed gets deleted rather than fixed. Not
taken until a second bypass is seen: `/implement` re-running the installed hook over every message on
the branch before the review, which catches rather than forbids, and a PreToolUse hook refusing the
flag, which binds the agent only and is still evaded by a script or `git commit-tree`.

**Reverse by:** from the parent of the commit that added this entry, reverting it — the line in
`delivery-implementer`'s never-list and the paragraph in `/pyhouse-git:commit` step 5 go with it.

### D207 — A skill generated from a book does not ship; it is a lens on the owning skill
Taken by the maintainer (2026-11-17, agreed in D204), after generating two skills from books with
`book-to-skill` — one from Vlad Khononov's *Balancing Coupling in Software Design*, one from Martin
Kleppmann's *Designing Data-Intensive Applications* (O'Reilly, 2017) — and asking whether they belong in
the catalogue. They do not ship. The summaries are accurate where they could be checked, but they are
reference, not obligations, and restate rules the catalogue already gives an owner: `coupling` is
Khononov's model restated with credit, and DDIA overlaps `persistence` and `at-least-once-delivery`, so
a rule would have two owners. They fire on studying a book, not on writing a service, so what an agent
writes does not change, and the model knows DDIA already. They would add about 900 characters to a
listing that already overruns its default (D205). And one bundles figures extracted from the book with
detailed chapter summaries, which a public marketplace cannot redistribute.

A book skill stays in the maintainer's own scope, or in the private sources repository where it is to be
versioned, and serves as a lens: read beside the owning skill to ask which obligation the book states
that the owner lacks. What is taken is a fragment, never the skill, and a fragment reaches a skill only
past five filters: (1) it is an obligation on code, not knowledge; (2) it passes lens 1 against the test
services in `QUESTIONS.md`, as a template line only where most of them have it; (3) an owning skill
exists and does not already state it, checked by a search of `plugins/`; (4) it is restated in the
catalogue's words without mechanism, the book cited in the decision record only; (5) an agent without
the rule gets it wrong — tried on a short prompt on Opus, since the model knowing a book is not the
model applying it unprompted, and a seen defect is what earns the rule. Each finding then goes through
`/review-skills` like any other. The procedure, the candidates already seen and the systematic form —
one agent per pair of book and owning skill, each finding verified by an agent that did not write it —
are kept in the sources repository.

**Reverse by:** from the parent of the commit that added this entry, reverting it — the sentence in
`CLAUDE.md`'s "Source material is evidence" goes with it.

### D208 — `pyhouse-secrets` refuses reading and destroying a file of secrets, never naming one, and first only logs
**That it first only logs ended by D221.**
Taken by the maintainer (2026-11-17, agreed in D204 as backlog items 117 and 120; settled while it was
built on 2026-11-18). An agent was kept out of dotenv files by a PreToolUse hook outside the catalogue,
kept by hand in two copies, which refused any command whose text held the name. Of the 359 refusals in
one project's transcripts (2026-10-16 … 11-13, labelled in the sources repository), 15 read values; the
rest named the file in a pattern, an exclusion, a document edit or a field path, checked it existed,
read a template, loaded it into a process, or edited or copied it without reading it. After a refusal
agents dropped the step silently (31) or hid the name from the check (11), worktrees were made without
their env files and removed without comparing them, and subagents never asked the person. The hook
missed reads all the same — a heredoc with a redirect, `$(…)` in a commit message — and every
destruction that did not name the file.

So the guard ships as a plugin of its own, `pyhouse-secrets`, outside the skill graph like
`pyhouse-git`, since dotenv files are not Python's; `pyhouse` depends on it, and it can be disabled
alone, a plugin's hook having no switch of its own. Its hook reads what a command does to a file named
like one of secrets — parsing quotes, `$(…)`, heredocs, pipelines, loops, variables and `cd` — rather
than whether the name appears. A file of secrets is `.env`, `.env.*`, `*.env` or `.envrc` in any case;
templates ending `.example`, `.sample`, `.template` or `.dist`, and files under the system's temporary
directory, which an agent made for itself, are not. Allowed: a mention; an existence or ignore check; a
check that prints no value (`grep -q`, `-c`, `-l`, `cmp`, `wc`, a hash, or a read piped only into one);
appending; editing in place; loading into a process unless the same command prints what it loaded —
`env`, `printenv`, an `echo` of a variable it may have set, an interpreter reading the environment, or
`set -x` tracing the load; a copy or move whose target is named like one, ignored by git as
`git check-ignore` reports, and absent, each file a glob or a copied directory carries checked alone.
Refused: reading content; removing one; `>`, `truncate`, `tee`, `cp`, `mv`, `git checkout` or Write
over an existing one; `git clean`, `rm -r`, `find -delete`, `rsync --delete` and `git worktree remove`
where one would go — the last without `--force` too, since git removes ignored files with the
worktree. A directory tree too large to walk is refused as unchecked rather than passed. Code passed to an interpreter is refused only
where a string literal in it is, by itself, a path to one; a copy through a variable, a pipe or a loop
is refused, since its target cannot be checked, and the refusal says to copy each file by its own
path. Not caught, as before: a script or a make target that reads one without naming it, a recursive
search over a tree holding one, and a deliberate rewording, which `delivery-implementer` and D206
already forbid. The refusal names what is allowed instead and says not to reword the command.

Replayed on the 348 of the 359 commands whose transcripts still exist: every one of the 14 value reads
is refused, and 7 of the other 334 are — the copies through a loop (2), a move to a path the project
did not ignore (1), a copy whose target directory no longer exists, so no ignore rule could be read for
it (1), a python script writing one (1), a byte of one printed in hex (1), key names printed (1). Copies
and overwrites were judged against today's file system, which has moved on since. The replay tool and its output are kept in the sources repository.

Its first release only logs: the plugin option `mode` defaults to `log`, which writes every decision
about a call naming a file of secrets to `decisions.jsonl` in the plugin's data directory, mode `0600`,
and refuses nothing; `enforce` refuses. An option, not a file or an environment variable, since Claude
Code prompts for it when the plugin is enabled and exports it to the hook. The log holds the command
text, which the session's transcript already holds. The hand-kept hook stays enabled until enforce is
turned on, so the log week is not a week without a guard, and the log shows what the new hook decides
on the same calls the old one refused; they are deleted the day it enforces. The article's give-up
valve, letting a call through after two refusals, is not taken. Python 3.9 and the standard library,
not POSIX `sh` as D65 chose for the commit-msg hook, since a hook that parses shell needs a parser; where
`python3` is missing the hook fails to start, which Claude Code treats as a non-blocking error, so the
guard is absent rather than in the way. Not taken: a rule in a universal skill that an agent never
reads a file of secrets — an agent's conduct, not an obligation on Python code, held by the hook and
by `delivery-change-contract` rule 9; and the commit-msg hook gaining the same log mode, which no
false refusal of it has asked for. `delivery-spec` rule 7, which sends every edit of a file of secrets
to the person as a script, is narrowed on a branch of its own.

**Reverse by:** from the parent of the commit that added this entry, reverting it —
`plugins/pyhouse-secrets/`, `tools/test_secret_files_hook.py`, its entries in the marketplace, in
`pyhouse`'s dependencies and in the indexes go with it, and the hand-kept hook stays.

### D209 — An edit to a file of secrets that needs no value the agent lacks is the change's, made without reading the file
Taken by the maintainer (2026-11-19, agreed in D208 as backlog item 122).
`delivery-spec` rule 7 sent every step that handled a secret to the person, and a step that edited a file
of secrets became a script the agent wrote and the person ran. It was written while the only guard an
agent met refused any command naming such a file, so the agent could not touch one at all. D208's count
shows that was the wrong line: of 359 refusals in one project, 15 read a value; the rest named the file,
checked it existed, loaded it into a process, or edited or copied it without reading it — none needing a
value the agent did not hold. Under rule 7 each such edit was a round trip to the person for nothing.

So the person's step keeps only what needs a secret's value or an account the agent lacks, or deletes
from an environment the person has not said is the agent's. An edit in the change's own checkout that
needs neither is the change's: made without reading the file — a check that prints no value, a line
appended, a copy to a new path the repository ignores. Neither a file the agent did not make nor a line
in it the change did not write is removed or overwritten, since the agent never held their values and
could not put them back: the file is ignored, so every branch of the checkout shares it, and a key
removed by a change that never lands is lost to the mainline. An in-place edit of a line already there,
or a key removed, stays the person's step. `delivery-change-contract` rule 9 states that;
`delivery-spec` rule 7 says such an edit is not a step for the person and points at it. The person's
script, where one is still needed, asks for each value as it runs and holds none in its text. Stated in
the skills, not left to `pyhouse-secrets`: `pyhouse-delivery` does not depend on it, and the rule must
hold with the hook absent.

**Reverse by:** restoring `delivery-spec` rules 7 and 8, `delivery-change-contract` rule 9 and its
description, `delivery-implementer`'s gate bullet, live-check step 3 and the paragraph after it, and the
reply list in `/pyhouse-delivery:implement` step 7, as of `93dcc15`.

### D210 — A fixed prompt set measures which skills an agent loads before it writes
Taken by the maintainer (2026-11-19, agreed in D204 as backlog item 108). The catalogue is judged by
what an agent builds from a short prompt, and that had been measured only by scripts written afresh
each time and then lost (D178, D182), so no two releases could be compared.

`tools/measure_skill_loading.py` runs each prompt of `tools/skill_prompts.json` through `claude -p` on
Opus, in a fresh git repository — empty for a new service, or a copy of `tools/skill_fixtures/hex-service`
— with only this checkout's plugins loaded and user settings excluded, and reports per run which skills
the `Skill` tool loaded, which catalogue files were read directly, and where the first write fell
(`Write`, `Edit`, or a shell command that writes a file or scaffolds a project). It reads the trace
without a model; what the code looks like stays a person's reading. Chosen by the maintainer: a run
stops at its first write, which is all the trace question needs, and `--full` lets it finish and keeps
what it wrote; two levels, the task alone and the task with "keep it quick and simple, I just need it
working today", since that is the prompt the catalogue exists for and a supportive prompt names its own
answer; prompts in English. Thirteen prompts are the test services of `QUESTIONS.md`, one each; eight
are D178's shape on the starting project, three naming the artifact and five not. `--setup` writes the
section `/pyhouse-universal:adopt` writes, read from that command so it cannot go stale, and the listing
budget `/pyhouse:setup` sets. No expected skill per prompt is recorded: which skill ought to load is a
judgement the report leaves to its reader. Not taken from ECC's `skill-comply`: its model classifying
the calls, its generated scenarios, and its advice to promote a rule to a hook below a threshold.

First use, the D178 replay (2026-11-19, `90cab50`, one run per prompt and level, raw in the sources
repository). Counting only runs that reached a write, a catalogue skill loaded before it:

| | task alone | "quick and simple" |
|---|---|---|
| the catalogue installed, nothing else | 12 of 18 | 3 of 20 |
| after `/pyhouse:setup` | 18 of 18 | 20 of 20 |

A rerun without setup, on the final prompt set, gave 15 of 21 and 5 of 21; its setup half was cut off
by the account's usage limit mid-run and is not counted. So the names alone carry the routing only
when the agent goes looking (D178's finding was about which skill, among runs that loaded one): under
the prompt this catalogue exists for, an agent with the plugins installed but no adopt section in
`CLAUDE.md` almost never loads one before writing, and with it always does. `/pyhouse:setup` is
therefore not optional polish but what makes the catalogue reach the code. The pilot also showed two
prompts that could not be done on the starting project — an assignee it did not have, a caller's
identity it did not know — so agents asked instead of writing; the fixture's task gained an assignee
and the second prompt became an edit of a task's title and assignee before the set was fixed.

The cost was underestimated: priced in API dollars it looked small, but the runs draw on the account's
subscription window, and the two passes, the second started without asking, emptied an almost unused
five-hour window in minutes. Every batch is the maintainer's call, started with a few prompts.

**Reverse by:** from the parent of the commit that added this entry, reverting it — the tool, the prompt
set and the fixture go with it, and backlog item 108 returns as of `90cab50`.

### D211 — The skill-loading tool asks before it spends the usage window
Taken by the maintainer (2026-11-21), who weighed reverting D210 for its cost and kept the tool with a
guard instead: the cost is in starting runs, not in the tool, and D210's runs were expensive because the
whole set was started twice, not because the tool exists. `tools/measure_skill_loading.py` now refuses
to start without `--only` unless `--all-prompts` is given, runs one session at a time unless `--jobs`
says otherwise (it was four), and before starting prints how many Opus sessions it will run and waits
for a typed yes — refused where stdin is not a terminal, unless `--yes` gave it in advance.
`--report-only` asks nothing, since it starts no session.

**Reverse by:** restoring `tools/measure_skill_loading.py` as of `4177cb1`.

### D212 — How to start a service is not written down for the live check
Taken by the maintainer (2026-11-21), closing backlog item 119 (agreed in D204) on its first step, the
count. The proposal was that a project keep one description of how to start its services and drive
them, which `delivery-implementer`'s live check would read first, instead of working it out each time.
Counted from the 28 implementer transcripts of every `/implement` run between the live check's arrival
(D194) and 2026-11-19, in the producer and the second project (sources repository,
`delivery/runs/2026-11-21-live-check-start.md`): 17 ran a live check; 13 of them found out how to start
in 0–6 calls and under a minute, four in 2–3.5 minutes, against runs of 11–100 minutes; a start failed
two or three times, each put right by the next call, and none left the service unstarted. The time went
to driving the service and to waiting for the person's consent. Where a project already describes its
environment — a stand README, a test environment's README, a memory file — the agent read it first,
which live-check step 1 already sends it to. So there was nothing for the description to save, and the
second step, writing one by hand and comparing three specs, was not run. Seen and left alone: in one
project agents brought the environment up differently each time, with no failure from it.

**Reverse by:** reopening backlog item 119 as of `419c5e9` when a count shows the live check losing time
or failing on starting the service.

### D213 — A security review before first exposure is installed beside the catalogue, not shipped
Taken by the maintainer (2026-11-21), closing backlog item 112 (agreed in D204) after the comparison
and one trial run (sources repository, `research/2026-11-21-security-review-candidates.md`). Read:
Cloudflare's `security-audit-skill`, Sentry's `security-review`, Claude Code's built-in
`/security-review` and Trail of Bits' `skills`. The built-in one reviews a branch's diff and is told to
ignore what was already there, so it does not answer a whole service before its first deploy. Run on
one FastAPI service at one commit, source-only: Sentry, one agent and about 0.32M tokens, reported eight
items with none false on reading; Cloudflare's `quick` profile, 32 agents and about 2.9M tokens, reported
thirteen leads, seven of them Sentry's run did not find, and narrowed several where Sentry did not; Sentry found
two Cloudflare did not, one of them the most urgent of the run. Neither replaces the other, and neither
is a rule set: they are audits, which is a tool's job, and a rule here states an obligation code is
written and reviewed against. So the catalogue ships nothing for this; the maintainer installs the
third-party skills beside it and runs Sentry, then Cloudflare `quick`, before a service is first
exposed. Cloudflare in Claude Code needs its parent's bookkeeping done by hand and confirms nothing
without an OS sandbox; Trail of Bits' `supply-chain-risk-auditor` was not run. Seen and left open: two
obligations no skill here states — an outbound fetch of a URL taken from untrusted content allows only
globally routable addresses and connects to the address it checked, and work over untrusted stored
content is bounded in size and time — whose owner, if any, is a separate question.

**Reverse by:** reopening backlog item 112 as of `7f3106a` when a run shows an audit missing what a
skill of this catalogue could have stated as an obligation.

### D214 — `change-reviewer` answers a project's own checks, read from the change's base
Taken by the maintainer (2026-11-22), closing backlog item 118 (agreed in D204) after the experiment it
asked for (sources repository, `delivery/steps/2-review/experiment-118.md`). A project may keep
`.claude/review-checks.md`, each check a trigger read from a diff, a check, and the incident behind it;
in find mode the reviewer reads it with `git show` at the left side of the range, never from the change,
answers only the checks whose trigger the diff matches, after its three lenses, and reports what one
turns up on its scenario like any other finding (D187). The catalogue ships no checks: the file is the
project's, written by its owner, so a review artifact still states none of the catalogue's own.
Measured on the producer with the reviewer of v0.35.0 plus that section, Opus, against the 2d
calibration: two checks written for its misses, D10 and D12, found D10 in 2 runs of 2 and D12 in 1 of
1, where seven runs without them found neither; the clean diff matched no check and gained no finding;
on one diff that played no part in writing them, a matched check found a real stale number its author
had not known of, and nothing false; every match decision was right. The five runs cost $12.00, each
cheaper than its 2d counterpart. The cost seen: a finding the lenses made in 3 of 3 runs without checks
was made in 0 of 2 with them, so the section says the checks come after the lenses and narrow nothing
they read; whether that sentence restores it is not measured. Left open: the base comes from the range,
so `/implement` passes nothing new.

**Reverse by:** deleting the section "The project's own checks" and the `Checks:` header line from
`change-reviewer` and the line from `/change-review`'s render, as of the merge of this change, when
review runs show checks costing more findings of the lenses than they add.

### D215 — The release note goes into the release commit, approved before the tag
Taken by the maintainer (2026-11-22). `/release` kept the release commit to the version fields and the
lockfile, and `/release-notes` ran after the tag, dated by it: so the tag named a tree without the note
that describes it, the note was read only once the tag could not be taken back, and each release took a
second branch and merge for its note. Nothing recorded that order; it was how D160 placed the command
beside `/release`. A project that set its own rule — the release commit prepends the entry, written with
`/release-notes`, and the tag goes on it once it has landed — released that way through its last
six versions without the note holding a release up. Now `/release` step 7, where a repository keeps its
notes in a file it writes by hand, runs `/release-notes` for the confirmed version, goes on only once
the person approves the draft, and commits it with the versions; `/release-notes` heads that range with
the version and dates it by the release commit. Where a tool owns the notes, they live only on the
forge, or none are kept, nothing changes; a version derived from tags gets a release commit holding
only the note.

**Reverse by:** restoring step 7 of `/release`, step 2 and step 5 of `/release-notes` and the
`CHANGELOG.md` line of `CLAUDE.md`'s layout as of the merge of this change.

### D216 — No rule on which failures a retry repeats: Opus separates them unprompted
Taken by the maintainer (2026-11-22), closing backlog item 110, which proposed an obligation in
`at-least-once-delivery` that a retry repeats only a transient failure and repeats a call only where
repeating it is safe. D207's filter 5 asks first whether an agent without the rule gets it wrong. One
full run of `flat-queue-consumer` (an SMS sent through a third-party API per queued message; Opus,
neutral, `--full`, no `--setup`, `$0.72`; raw in the sources repository) loaded `flat-entrypoint` and
`at-least-once-delivery`, neither of which states the rule, and built it anyway: transport errors, 408,
429 and 5xx return the message to the queue for the broker's bounded redelivery, any other 4xx and an
unparseable body go to the dead letter at once, every send carries the message's id as an idempotency
key that a redelivery repeats, and the message is acknowledged only once the gateway accepted it, with
a test for each branch. `at-least-once-delivery` rule 6 may have prompted the key; the split between a
transient failure and a rejection it has nowhere. One run is thin evidence, and the rule passed lens 1;
but a rule an agent already follows is a line every reader pays for with no output changed.

**Reverse by:** reopening backlog item 110 as it stood before this entry, when a generated service is
seen retrying a rejection or repeating a non-idempotent call.

### D217 — A read, a decision in code and a write back is guarded where two callers can change one record
Taken by the maintainer (2026-11-22), closing backlog item 114. D207's filter 5 asks whether an agent
without the rule gets it wrong, and three full runs of `hex-edit-task` ("Let users change a task's title
and assignee after it has been created.", Opus, neutral, `--full`, on `tools/skill_fixtures/hex-service`;
two without `--setup`, one with it; $0.47, $0.50, $0.87; raw in the sources repository) all did: each
edit handler read the task, changed it and saved every column back unguarded, so an edit racing
`/complete` writes `done` back to false. The run with setup loaded `hex-application` and copied its
`UpdateFooHandler` almost verbatim — the catalogue's own template taught the defect — and none of the
three loaded `persistence`. So the obligation is owned by `persistence` rule 16, widened rather than
renumbered since its number is cited across the catalogue: a write computed from a value the same
callable read is conditional on that value still holding — an atomic update (the only form for an
aggregated column, rule 17), a version or compare-and-set guard, or a lock the read takes in the
writing transaction — and a guarded write that finds it changed refuses. As D169 did for the ordering
guard, no template gains the version: it is prose beside the template an agent copies —
`hex-application` after `UpdateFooHandler`, stating that two requests one async process serves are two
callers and that the guard holds unless one writer per record is guaranteed, and `hex-persistence`'s
`REPOSITORY.md` rule 9 for the relational binding — with the consequences carried to the test and the
route: `test-principles` *Datastore contract* rule 6 requires the stale-version test,
`hex-test-repository-contract` says the update test reads back the next version, and
`hex-restapi-endpoint` declares 409 on a guarded update. Not done: the version in any template, and a
rule in `hex-store-repository`, whose template has no update and whose obligation rule 16 already
states. Whether the prose is reached when the template is copied is not yet measured.

**Reverse by:** restoring rule 16 of `persistence`, the paragraph after `UpdateFooHandler` in
`hex-application`, rule 9 and the header of `hex-persistence`'s `REPOSITORY.md`, *Datastore contract*
rule 6 of `test-principles`, rule 1 and the comparison paragraph of `hex-test-repository-contract`, and
the update route's comment and `CONTRACTS.md` row of `hex-restapi-endpoint`, as of the merge of this
change.

### D218 — A lock guards a record only where every writer that read it takes the lock
Taken by the maintainer (2026-11-23), answering what D217 left unmeasured: whether the prose beside
`UpdateFooHandler` is reached when the template is copied. One full run of `hex-edit-task` on v0.40.0
(Opus, neutral, `--full`, `--setup`, $1.17; raw in the sources repository) loaded `hex-application`
and not `persistence`, as none of the four measured hex runs has, and guarded its new edit handler — not
with the version the paragraph names, which it rejected because the fixture has no migrations, but with
a lock its read takes in the request's transaction. It left the fixture's `CompleteTaskHandler`, which
reads and writes every column back, reading without the lock, so a complete that starts after an edit
still writes the old title back; its report said the race was closed. So `persistence` rule 16 states
that a lock guards a record only where every callable writing it from what it read takes that lock
first — a writer that reads nothing, an atomic update, needs none, and rule 17 forbids it the read — and
`hex-application`'s paragraph says the same of the lock as the alternative to the version, citing rule
16, since that paragraph is where the agent decides. Not taken: a sentence that a version fails the
same way against a writer that does not advance it, since `hex-persistence`'s one `update` advances it
for every handler and no run has shown a writer bypassing it.

**Reverse by:** removing the lock sentence from `persistence` rule 16 and from the paragraph after
`UpdateFooHandler` in `hex-application`, as of the merge of this change.

### D219 — No retrospective command and no differential check: backlog 87 and 121 closed unbuilt
Taken by the maintainer (2026-11-23). Both waited on an event outside this repository, and neither
event had come. Item 87 proposed `/retro`, a run over released changes for the defects found after
each landed, which check let each escape, and the rule or test that would close it; it waited for such
defects, deferred by D192, and D214's project review checks have since given an escaped defect a
place to be written down where it is fixed. Item 121 proposed that a change whose goal is unchanged
behaviour — a generated service rewritten into a family's layout — be checked by running the old and
the new code on the same inputs and comparing what each leaves behind, every intended difference named
in its spec; it waited for such a rewrite to go through `/implement`, and the article it came from is
one team's practice on another setup. Nothing in the catalogue changes.

**Reverse by:** reopening either item from its text as of the parent of this entry's commit — 87 when
defects found after a change landed show a pattern no review check catches, 121 when a rewrite through
`/implement` loses a behaviour its tests did not catch.

### D220 — The release note is committed with the release without a stop for approval
**Narrowed by D277**: an open question the note leaves is answered before the release commit, and a commit already landed is not amended.
Taken by the maintainer (2026-11-23), doing backlog item 124. D215 had `/release` step 7 go on only
once the person approved the note, so that it was read before a tag that cannot be taken back. Across
about 30 releases of this repository the maintainer never read or changed a note, so the stop cost a
turn on every release and caught nothing. And the reason does not hold at that point: `/release`
pushes nothing unasked, so until the push the tag is local and a wrong note is corrected by amending
the release commit and creating the tag again. Now step 7 runs `/release-notes` for the confirmed
version and goes straight on, and shows the committed note in its report. The version stays the
release's one question, and the push stays an explicit request. A repository whose own rules ask for
the note to be read first keeps the stop: those rules win, as `/release-notes` step 1 already says.
The open question, keeping the stop by default, was settled the other way: a stop nobody uses costs
every repository, and the one that wants it says so in its own rules.

**Reverse by:** restoring step 7 items 1 and 5 and "What this does not do" of `/release`, and the
description, the opening and step 5 of `/release-notes`, as of the parent of this entry's commit.

### D221 — `pyhouse-secrets` refuses by default
Taken by the maintainer (2026-11-24), on the log week D208 asked for. From 2026-11-19 to 11-24 the hook
recorded 63 calls naming a file of secrets in 11 sessions, and would have refused two: a `git grep`
printing lines of `*.env` files, and a `git worktree remove` of a worktree holding one. Both are what it
exists to refuse. None of the 61 it allowed read a value. On the same calls the hand-kept hook refused
47, so 45 of its refusals were false. In use only the read and directory-removal rules fired. Copies,
overwrites, truncation and loading were judged only on D208's replay of 348 past commands, and a
longer wait would not have exercised them either.

So the option `mode` now defaults to `enforce`, and `log` is the opt-out for a project that wants to see
what it would decide first. The hook refuses whenever the option is anything but `log`, unset included,
so a missing value leaves the guard on rather than off. A value stored when the plugin was enabled is
kept: an install that took the old default stays at `log` until it is changed in `/plugin`. On the
maintainer's machine the option is `enforce` and the hand-kept hook is removed from both places it was
installed, as D208 said it would be on the day the plugin enforces. The `permissions.deny` entries for
reading dotenv files stay, since D208 did not count them as part of the old hook. The rest of D208
stands. That includes keeping every decision in `decisions.jsonl` in both modes, which is what this
entry was decided from.

**Reverse by:** restoring the option's default and order in
`plugins/pyhouse-secrets/.claude-plugin/plugin.json`, the mode line and the docstring of
`secret_files.py`, `test_modes` in `tools/test_secret_files_hook.py`, and the `pyhouse-secrets`
sentences of `README.md` and `CLAUDE.md`, as of the parent of this entry's commit.

### D222 — A spec's author asks only what the person alone can decide, and asks it together
**That neither group's specs were corrected afterwards is wrong for one of the two (found 2026-12-01).** It
had written four points for a third person, each with what was taken meanwhile; the answers changed
three, and four ready specs were corrected before they were implemented. The rules stand: the changed
points were about money and users, which rule 12 asks. The reverse condition below starts from
these corrections, not from none.

Taken by the maintainer (2026-11-30). `/pyhouse-delivery:spec` step 2 asked for "one question per turn".
In a week in which 122 specs were implemented, the person took the recommended option in 63 of the 78
questions asked while the system was designed, one group of 18 specs spent 320 minutes waiting for
answers, and about seven answers changed the design, nearly all on what the product does. Two groups
written with the decisions delegated asked nothing, and their specs were not corrected afterwards.
`delivery-spec` rules 12 to 14 now say what is asked, that what is not asked is listed as assumptions in
the message that shows the draft, and that independent questions go in one message. The assumptions stay
out of the spec, which already states what was decided, and answer the case against asking less:
free-text corrections to a shown draft changed the design too.

The rules are the skill's and not the command's, because in the first group 23 of 23 authors loaded the
skill and did not run the command. They stand at the end so that no rule cited elsewhere is renumbered.
A question with one reasonable answer is not asked even where the matter is the person's: the
maintainer accepted that this can hide a decision they would have made otherwise, since the assumptions
show it. Too little was asked where a ready spec's goal, scope or contracts had to be corrected, which
rule 10 already records in the spec.

**Reverse by:** removing rules 12 to 14 and their clause in the description and the two index lines, and
restoring `/pyhouse-delivery:spec` steps 2 and 3, as of the parent of this entry's commit, when
corrections of ready specs show decisions the person was never asked.

### D223 — A spec's statement about another system is checked against it, or marked unchecked
Taken by the maintainer (2026-11-30). `delivery-spec` rule 8 set statements against "the code, the data
and the records themselves", and a system the project uses but does not own is none of the three. Two
defects reached a release that way: a spec stated when a gateway refuses a request, untrue of the
version installed, and a batch was built on what another service's contract accepts per item. Such a
statement, where the change relies on it, is now set against that system's source, the documentation of
the version in use, or a measurement. Where none is possible, or the person did not agree to the one
that is, the statement is marked unchecked and may stand in a ready spec: holding the spec back would
stop work on every system that cannot be reached, and the mark lets the person accept the risk
knowingly. Consent for a check that costs money or calls the system was already rule 8's.

**Reverse by:** removing the sentence from rule 8, the one from rule 9, the clause in the description and
the two index lines, and the words in `/pyhouse-delivery:spec` step 5.

### D224 — Delivery keeps its clauses about an index of specs
Taken by the maintainer (2026-11-30), closing backlog item 131 with nothing changed. It proposed
removing from `delivery-spec` rule 11, `/pyhouse-delivery:spec` and `/pyhouse-delivery:implement` the
clauses that keep an existing index's row in step with a spec's status: with up to five branches at a
time, that one line was the conflict in at least seven merges of one adopted repository, and another
repository of the same system that kept no index missed nothing in 44 specs. But D199 makes no index, so
the cost falls only on a project that chose to keep one, and it can stop without a change here. Removing
the clauses would leave a project that keeps one with rows that go stale.

**Reverse by:** removing those clauses, when a project that wants its index and generates it, or says
in its own `CLAUDE.md` how it is kept, is made to edit it by hand because of them.

### D225 — The implementer waits for its commands without ending its turn
Taken by the maintainer (2026-11-30), doing backlog item 132 after reproducing it. Where
`/pyhouse-delivery:implement` was run by a subagent an orchestrator had started, implementers' reports
reached the orchestrator: about 50 of its 109 messages were forwarding, and one forwarded instruction
stopped a working implementer in its gate. The cause is Claude Code's (2.1.332): a subagent that ends
its turn to wait for a command wakes the agent that started it with a notice that carries no report; the
woken agent answers that it is waiting, is made to hand back, and its run ends, so the report goes to
the session above. Of 90 implementers started by a subagent in that run, all 40 whose report was lost
had ended a turn to wait and had a caller made to hand back; none of the 31 without both lost one. A
background start is not needed: in all 96 cases a subagent's foreground command was moved to the
background after 180 seconds, 81 of them having asked for ten minutes.

Four nested probes, one run each: the report was lost when the child ended its turn on a background
command, and reached its caller when nothing ran in the background, when the child waited in the
foreground, and when a command of 260 seconds was moved to the background and waited for in a short
foreground call. So `delivery-implementer` now says not to end a turn while such a command runs. The
180 seconds are not written down, being one version's. `/pyhouse-delivery:implement` is unchanged, since
the caller cannot help being made to hand back. Not yet seen on a real gate.

**Reverse by:** removing the paragraph from *Checking your work* of `delivery-implementer`, when Claude
Code lets an agent wait for a child that is waiting on a command, or delivers the child's report to it.

### D226 — The review moves to `pyhouse-delivery`, which stops depending on Python
**That `change-reviewer` cites a Python skill where one is installed ended by D268.**
Taken by the maintainer (2026-11-30), doing backlog item 130 and the first step of 126. Specs are now
implemented in repositories that are not Python: 37 of them in a TypeScript frontend, where delivery and
`change-reviewer` worked unchanged. Installing them brought eighteen Python skills along, and 34 of 71
implementer runs loaded `test-principles` because the agent named it. No harm to the code was found;
what is bought is that such a repository installs no Python.

The only real dependency was the review, which `/pyhouse-delivery:implement` runs. The command and the
`change-reviewer` agent move out of `pyhouse-universal` into `pyhouse-delivery`, which then depends on
nothing. A plugin of its own for the review was built first and dropped before it landed: it added an
eighth plugin and a dependency for one command and one agent, and no one was seen to install the review
without delivery. What that costs is that a repository which writes no specs takes the two delivery
skills with the review. No alias is left behind: it would call a plugin `pyhouse-universal` does not
depend on. A project with `pyhouse-universal` or a family and no delivery loses the command until it
installs `pyhouse-delivery`, and one that got `pyhouse-universal` only through delivery installs it
itself.

What delivery took from `test-principles` is stated in delivery without a language: a test asserts the
result itself, and a fix's regression test is seen failing on the symptom, with the same exception and
the same record of it (`delivery-spec` rule 2, kept in agreement with *A defect's test*). The skill is
still named, for a Python project where it is installed, so it goes on loading there. Levels and
substitution are the project's own test rules. `change-reviewer`'s citations of Python skills are
conditional on their being installed.

**Reverse by:** moving the command and the agent back to `pyhouse-universal`, with `change-reviewer`'s
wording, and restoring the dependency, description and keywords of `pyhouse-delivery`, the description
and keywords of `pyhouse-universal`, `marketplace.json`'s description, `delivery-spec`,
`delivery-change-contract`, `delivery-implementer`, `/pyhouse-delivery:implement`, `CLAUDE.md`,
`kickoff.md`, both READMEs, `CONVENTIONS.md`, the lines this entry put under D187 and D188, and backlog
items 123, 126 and 130 with the Agreed range, as of the parent of this entry's commit. A repository that
wants the review and no specs is the reason to split it out, into a plugin that repository and one that
writes specs can each install.

### D227 — No catalogue rule asks whether a fix earns a review check: backlog 123 closed unbuilt
Taken by the maintainer (2026-11-30). Item 123 proposed that the catalogue ask, when a change fixes a
defect already on the mainline, whether the review should have caught it, with an entry for
`.claude/review-checks.md` on a yes (D214). It waited on an adopted repository whose `CLAUDE.md` had
asked exactly that since 2026-11-22. Its fixes since then were read in git and in the transcripts kept
on one machine: 25, of which 21 are counted, three having been made elsewhere and one branched before
the line.

The agents follow the line without the catalogue: 12 of the 21 raised the question. Three more fixed
defects that were only on the development branch, and the other six a deployment value or another
system's behaviour, which by their commit messages no diff could show. What is lost is lost above the
implementer. Of the 12, five reached the maintainer, as three questions: one yes, which became a check,
and two noes. Seven stopped at the agent or the orchestrator between them, which a rule for the agent
fixing the defect does not reach, and one more question to the person runs against D222. One loss is
plain: one class of defect was fixed twice in a day, the second fix's message said what the review had
never asked, and no check was written.

Nor is the return of checks shown. About 45 reviews read the file and its three checks matched 13 times,
with one important finding, which the reviewer also put under a lens, so that it may have been found
without the check. The check that matched most also missed a defect in its own subject: the branch that
brought it in was reviewed, the check matched, and nothing was found.

D226 had settled the item's open question of an owner, the review and the fix's implementation now being
in one plugin. A line in `/pyhouse-delivery:implement`'s hand-over, proposing a check or saying why there
is none, was weighed and left out: it passes through the same agents.

**Reverse by:** reopening the item from its text as of the parent of this entry's commit, when a defect
gets past a review that a check proposed for an earlier one, and never shown to the person, would have
caught.

### D228 — `change-reviewer` gains no question on a dropped failure or a regenerated snapshot: backlog 133 closed unbuilt
Taken by the maintainer (2026-11-30). Item 133, from the review of D226, named two gaps in the reviewer's
lenses. Lens 2 question 1 asks what a call raises and whether it is caught or escapes, and nothing asks
about a failure that is neither, only dropped: an error value ignored, a promise nobody awaits, a
background task whose result nobody reads. Lens 3 question 4 names "a test", and the reading steps skim
generated and data files, so a stored snapshot regenerated to match broken output need not be classified
as form or meaning. Both gaps are in the text, confirmed by the verifier of that review.

Neither is seen to have let a defect through. The reports on the week D222 describes, in which 122 specs
were implemented, trace thirteen findings of two end-to-end runs to where each began. Two are failures
that went unreported, and both began in code older than that week's work; the reports do not say whether
the review had ever read it. No report mentions a snapshot or a golden file. These are the reports on
one project, searched, and not its transcripts or its code.

Against that stands a cost already seen: with the section D214 added, a finding the lenses had made in 3
runs of 3 was made in 0 of 2. Two clauses are smaller than a section, but whether they cost a finding
could only be told by runs that spend the usage window, for gaps no defect has come through. A project
that meets one writes a check of its own in `.claude/review-checks.md`.

**Reverse by:** reopening the item from its text as of the parent of this entry's commit, when a change
the review read lets through a dropped failure or a snapshot regenerated to match broken output.

### D229 — A feature's spec is read by an agent that did not write it, before it is ready
Taken by the maintainer (2026-11-30), closing backlog item 128, which proposed that step 4's check of the
spec's statements be done by an agent that did not write them. The week D222 describes was read again
before building it: the first reviews of one group of 19 specs whose authors had all loaded the command
and had been told to check every statement, so that what a reviewer found there it found after the
author's own check. The reports and their severities are the reviewers', not checked against the code;
the kinds are one reader's, one per finding.

Of 41 findings the reviewers called blocking or major, 5 were a statement about today's system that was
false or unchecked, though the reviewers were told to open at least thirty and most did. 16 were a
contradiction of a decision record or of a neighbouring spec, which the authors had been told to check
and had not seen. 16 were silence: what breaks, or is left unproved, if the spec is built as written — a
list that deadlocks, a country code the format reads as false, a process that cannot start after a
rollback. 4 were form. So the statements stay the author's to check, as they are written, and the new
reading asks the other two questions and is told not to repeat that check. It asks nothing about form.

The reading is an addition to the author's check and not the replacement the item asked for, against
D192's reading that a step earns its place: here a self-check of the same kind had been made and had
missed. It is limited by what the week also showed. One reading and one recheck, because the correction
of one deadlock added another and one spec's correction broke its neighbour. One reviewer for specs
written together. None for a fix, whose symptom is reproduced. Nothing is told to the reviewer about the
spec, where that week's reviewers were given the author's choices to judge, so its catch here may be
smaller. The cost there was about 102 million tokens read from cache for the 19, 5 million a spec with
rechecks and with four readings that returned no report.

It binds every feature, though the 19 were a linked group written in parallel by different agents, where
a contradiction between neighbours is likelier than in one spec written alone. Whether a single small
feature gains from it is not known.

The rule is in the skill, at the end so that nothing is renumbered, since authors load the skill without
the command (D222); the command starts the reviewer, and where none can be started the person is told
before they accept the spec.

The check of the statements is now made as the draft is written, so a statement refuted before anyone has
been shown it is corrected by the author alone, where rule 8 had every such correction made with the
person. What D189 guards, a correction to something the person has seen, stated or recorded, still waits
for them. Rule 3 is narrowed the same way: a draft is brought to the decision it contradicts by its
author, the answer being one (D222), and a ready spec only by the person.

**Reverse by:** removing rule 15 and its clauses in rules 3, 8 and 9 and in the description, the
`spec-reviewer` agent, and the words about it in the two indexes, `CONVENTIONS.md`, `README.md`,
`CLAUDE.md`, `kickoff.md` and the manifest, and restoring `/pyhouse-delivery:spec` as of the parent of
this entry's commit — or limiting it to specs written together or that implement a decision record — when
the readings of specs written alone find nothing that changes them.

### D230 — The catalogue is not split by subject: backlog 126 closed after its first step
Taken by the maintainer (2026-11-30). Item 126 proposed splitting the catalogue into Python, delivery and
perhaps git with releases, each in a repository or a marketplace of its own, with its own versions, tags,
`DECISIONS.md` and `CHANGELOG.md` and a name that does not say Python. Its first step landed as D226: a
repository in any language installs delivery with the review, git and secrets, and no Python, which was
what the split was wanted for.

What is left buys little today. One project in another language uses the catalogue, and no skills for
its language are written. It would cost several repositories where there is one, the moving of installed
plugins, and a settlement of what the one repository holds together now: the four rules `CLAUDE.md`
states for git and Python both, `/pyhouse:setup`'s dependency list and the three commands it runs, which
part `tools/` goes with, and whether git stays apart from delivery.

It is closed and not kept as proposed, since it waited on no decision but on a second language having
skills of its own.

**Reverse by:** reopening the item from its text as of the parent of this entry's commit, when a second
language has skills of its own.

### D231 — `CLAUDE.md` keeps what every session needs; the rest loads when it applies
Taken on the maintainer's remark (2026-12-01) that the file stood at 360 lines where Claude Code's
documentation asks for under 200, since a longer one is followed less well. An `@import` would not have
helped: an imported file loads with the one importing it.

The invariants, the source-material section and the two indexes moved word for word to
`.claude/rules/catalogue.md`, scoped by `paths` to `plugins/**` and `.claude-plugin/**`, and
`## Releasing` to `RELEASING.md`, a name `/release` and `/release-notes` already look for. One sentence
was corrected on the way: it still said `meta-skill-author` asks for an index generator. `CLAUDE.md`
keeps the branching section, the layout and the commands whole, and a pointer to each file. The review
bullets that `QUESTIONS.md` states as questions are gone from it, and *What it is for* is shortened. A
skill for the invariants was not taken: it loads on a description match, and these must not depend on
one. Deleting what `meta-skill-author` also states was not taken either; it is a change to content.

Seen to load: the rule came into a session, unasked, when it read a `SKILL.md` under `plugins/`. Loading
in a subagent was not tried.

What it costs: the rule is absent until a matching file is opened, and again after a compaction, so
`CLAUDE.md` says to read it before planning a change to a skill, `/kickoff` and `catalogue-reviewer`
read it by name, and the one line on supplied material stays in `CLAUDE.md`, since that material can
arrive before any file is opened.
**Reverse by:** from the parent of the commit that added this entry, restoring `CLAUDE.md`, and deleting
`.claude/rules/catalogue.md`, `RELEASING.md` and their lines in `kickoff.md`, `catalogue-reviewer.md` and
`commit.md`.

### D232 — A review asks what shows that an added rule is needed
Taken by the maintainer (2026-12-01), from backlog item 135. A rule an agent already follows is a line
every reader pays for with no output changed: D216 closed one on that ground, and filter 5 of D207 asks
it of a fragment taken from a book. Nothing asked it of any other rule, so one written ahead of any
failure met no such question: `python-process-stop` (D155) was withdrawn by D156 because it answered no
defect seen in a generated service.

Lens 3 of `QUESTIONS.md` now asks it, of a rule the change adds or widens. Asked of rules already there,
it would propose undoing recorded decisions wholesale, and a rule an agent follows unprompted may still
be what a review holds code to. The verifier checks the defect or the run named, not whether a model
would follow the rule, which only a run settles and a run is the maintainer's call (D211). Two things the
item did not name had to give way for the question to be answerable: `catalogue-reviewer` drops a finding
tied to no test service, and severity made one that changes no test service's result a `Nit`. This
question's finding has no test service by nature, so both except it.

It is not asked of a rule a finding proposes, as question 4 of the same lens invites: a reviewer runs
nothing and rarely has a seen defect to name, so question 4 would go unanswered, and the maintainer
already decides which findings are applied.

Against it: a rule may be worth stating as a review criterion alone, and the maintainer can already
refuse one; a reviewer who cannot run anything may take a named defect on trust. It is untried: no change
adding a rule has been reviewed with it.

**It worked if** a review drops or returns an added rule for want of a defect or a run, and the
maintainer agrees. **Reverse by:** from the parent of the commit that added this entry, restoring
`QUESTIONS.md`, `catalogue-reviewer.md` and the sentence in `kickoff.md`.

### D233 — A periodic report on how the catalogue is used, for the maintainer alone
Taken on the maintainer's request (2026-12-02). A week of heavy use had been analysed once by hand, with
scripts written for that week, and its numbers survived only because someone thought to keep them:
transcripts are deleted after about 30 days. `/usage-report` makes that repeatable. A script counts,
three analysts read digests of the sessions, one verifier tries to refute what they claim, and the report,
the numbers and one row per day and project go to the private sources repository. It also checks the
conditions this file and the backlog leave open — `It worked if`, `Close unbuilt if` — which nothing read
on a schedule until now.

Renamed the same day, from `/usage-report` to `/retro`, with its analyst: the report answers what worked, what
did not and what to change, and the old name promised numbers. The sources repository is the lab of D234.

It is not the `/retro` that D219 closed: that was a command for projects, run over a released change to turn
an escaped defect into a rule, and it waits for what D219 says. This one ships in no plugin, concerns the
maintainer's own use, and writes nothing into the catalogue: an idea becomes a backlog entry only when the
maintainer takes it.

Seen to count right: run on the week analysed by hand, the script gives its 95 questions, 73 recommended
options taken, 19 interruptions, peak of 27 subagents and 122 specs implemented. The reading half is untried.

What it costs: four subagents a run, drawn on the usage window, hence the cap in the command; and the format
of the transcripts is Claude Code's own, undocumented, so a release can break the script. A field that is gone
would have counted as nothing, silently. Since the same day the script checks the shares of records that carry
what it relies on, and on a low one exits 3 and leaves the kept rows alone. It raised no alarm on any of the 30
days from November 2, over 16 releases of Claude Code, and one on each of eleven ways of spoiling a copy of the
transcripts. Too few records say nothing: under five questions in a period, a lost answer is not seen.

**It worked if** within a few reports an idea from one is taken, or a condition here is settled from one.
**Reverse by:** deleting the command, the agent and `tools/usage_stats.py`, and their lines in `CLAUDE.md` and
`kickoff.md`, from the parent of the commit that added this entry; the reports in the sources repository stay.

### D234 — The private repository is `pyhouse-lab`, and its layout is frozen
Taken by the maintainer (2026-12-02). The sources repository had grown a folder per occasion: the same kind of
study lay in `research/` and in `delivery/runs/`, an article in one place and its reading in another, and
`delivery/` was laid out by the steps of a build that had ended, under a status file eleven minor releases
behind. Agents chose the folder, so each session added to it. Now a folder is chosen by where the material came
from — `external/`, `book-skills/`, `studies/`, `experiments/`, `discussions/`, `retro/` — each item is a dated
folder with a `README.md`, and no status is kept there: open work is in the backlog, decisions are here.

The layout is stated in the lab's own `CLAUDE.md`, pointed at from this repository's, since a nested one does
not load for a session that writes through the shell, and refused by a pre-commit hook there. A folder for a
new kind of material is the maintainer's call. The name follows the contents: outside sources are one folder of
six, and "meta" already means, in a project of the maintainer's, a repository that holds others.

Paths of the old layout in this file are history and stay; the lab's `MOVED.md` maps each to the new one.

A retro's folder is named for its period, `<first day>_<last day>`, not for the day it was written, like the
other folders are (same day): a name like `2026-12-02-november` said neither which days a weekly report covered
nor, past a month, which month.

What it costs: a hook is local to a clone and must be switched on in each; a topic's material is spread over
folders by its kind, and a search finds it where a theme folder would have listed it.
**It worked if** the next months add no folder the maintainer did not ask for, and none is wanted.
**Reverse by:** `git mv` back along `MOVED.md` in the lab, and the paths in `CLAUDE.md`, `kickoff.md`, `retro.md`,
`.gitignore` and `tools/measure_skill_loading.py`, from the parent of the commit that added this entry.

### D235 — What a test's reset costs does not grow with the schema
Taken by the maintainer (2026-12-03), from backlog item 136. `test-principles` reliability rule 2 asked for an
empty store at every test and said nothing of what emptying it costs. It now says that cost does not grow with
the schema, and a test that takes no store does not pay for one. `flat-test-integration-setup` says, under
`## Other bindings`, that a store emptied table by table asks which tables hold rows and empties only those,
and that where some integration tests reach no relational store its conftest sits in the directory of those
that do.

In one suite of 2932 integration tests over a relational and a column store the reset outweighed the tests,
median 0.12 s against 0.02 s for the body. Emptying only the tables left with rows, asked of the store in one
query, took the local run from 445 s to 254 s, every test passing in file order, and on the CI runner, for the
2738 of them its main job runs, from 1847 s to 708 s on two processes, one run each. The cost was the
column store, emptied one table per round trip: 72 ms for 21 empty tables, against 15 ms for one relational
truncate of 61. A suite with one small relational store gained nothing (404 s to 400 s; 123 s to 132 s on
four processes). Tests that take no store paid anyway: in the first suite about 1,800 cases paid the column
store's reset without asking for that store, and in a second, whose conftest has this template's shape,
about 186 cases needing no store paid the relational one — counted from the source, not timed. Both suites'
agents load the catalogue. Measured with the method in the lab repository, `studies/2026-12-01-test-suites/`.

Decided against: changing the Postgres template's `truncate_all`. Its one statement for every table is one
round trip however large the schema, the measured gain was nil, and lens 1 refuses a line most services
would not need; one sentence there says why it stays whole.

Against it: a truncate of every table restarts every identity, a selective one only those of the tables it
empties, so a test that asserts a generated number comes to depend on order. Seen once and not traced, a
column-store run after the faster reset failed twice, a query killed while pending and one row too many,
which may be a write or a cancellation still in flight from the test before: a reset that asks what holds
rows does not see work still in flight, and a faster one leaves it less time to land.

**It worked if** a generated suite's teardown stays below its tests' own time as its schema grows.
**Reverse by:** restoring `test-principles` and `flat-test-integration-setup` from the parent of the commit
that added this entry.

### D236 — A migration is tested by the chain, and the schema it produces by a test at head
**The revision's own test superseded in part by D279**: once shipped it may go, and need not.
**The run listed once superseded in part by D277**: only where the project's migrations have a reverse.
Taken by the maintainer (2026-12-03), from backlog items 138 and 141, built together: 141's gap opens only
once 138 removes the per-revision tests. `persistence` rule 20 asked for one round trip of the history, while
`hex-test-repository-contract` named a `test_<NNNN>_migration.py` file and specs listed each revision's upgrade
and downgrade, so agents wrote a test file per revision. Rule 20 now gives a revision a test of its own only
where its upgrade rewrites or deletes rows, or refuses to run on some of them, and drops that test once the
revision has shipped everywhere; the hex test skill points at it, and `delivery-spec` rule 5 leaves a schema
change's reverse to a run of the whole chain, or lists that run once where the project has none — a rule the
two plugins state each in its own words, registered in `.claude/rules/catalogue.md`. Rule 20 also asks the
declared and the migrated schema to agree on every constraint the code relies on, a test at head comparing
what the comparison tool does not; `REVISION.md` of `hex-persistence` and `SETUP.md` of `flat-persistence`
name the two kinds Alembic skips, and the flat one now runs the comparison too, as the hex one already did.

In one suite 296 of 2932 integration tests (10%), matched by file name, were per-revision migration tests and
took 49% of the workers' time, most asserting the DDL restated or the down and up the chain already runs; the
suite had no round trip of the whole history, and 214 tests of one revision each. Reworked, it has the round
trip and 49 revision tests, those that move or refuse rows, and went only from 490 s to 426 s: each remaining
test climbs the chain to its revision first, about 20 s of a worker each. The rule saves writing and reading;
the deletion clause is what returns minutes. The tool compares neither a CHECK constraint nor a partial
index's predicate, found in two projects; in one about 20 CHECKs were asserted only by their own revision's
test, never at head, and its rework added one test at head: every CHECK the metadata declares, with its
definition.

Against it: the 296 are counted by name and include the chain's own tests; a test kept until its revision
ships needs someone to delete it; a test that reads the store's catalogue is store-specific, so the obligation
is in `persistence` and the two kinds only in the bindings.

**It worked if** the next migrations add no test that restates DDL, and a generated service's suite fails when
a revision drops a CHECK. **Reverse by:** restoring `persistence`, `hex-test-repository-contract`,
`hex-persistence` (its `SKILL.md` rule 4 and `REVISION.md`), `delivery-spec`, `SETUP.md` and
`.claude/rules/catalogue.md` from the parent of the commit that added this entry.

### D237 — A test is written for a defect its author can name, whatever a spec lists
**What it kept as a test by its criterion — a deployment's values, a deploy's rollback, a secret, an alert's metric name — reversed by D260; the criterion stands.**
Taken by the maintainer (2026-12-03), from backlog item 139. `test-principles` asked nothing of a test's
subject, and `delivery-implementer` wrote one test "per contract and per path the spec lists", so a spec line
naming a removed error code or a setting that must be absent became a test that fails only on an edit of
that text. Of 27 such tests traced in two projects most came from a spec or plan an agent wrote; of 157 whose
writing was found, 145 were written by a spec's build, none asked for by a review; six repositories written
without the catalogue test their own CI file. Across ten repositories, about 12 800 tests, each verdict to
delete checked by an agent naming the defect the test would catch: about 950 to delete, 80 to shrink, 65
refuted; about 5% without the catalogue and 10% in the project built from specs, one sample.

Almost every refutation was a configuration-looking test that was the only guard of a silent production
failure — a deploy that must not roll back after its migration ran, a secret never overwritten with an empty
value, an alert's metric name, a value stored or sent with no second source — so the item's "no test of a
copied text" gave way to the criterion they found: keep a test whose mistake would pass silently or do harm
in production, write none whose mistake fails loudly before the change ships — the type check, the build or
another test the suite runs reds on it, where a crash once deployed is not loud. By it 23 of
31 alert-rule tests stayed and 11 of 33 deploy-script tests. Where a copy went and left a gap, the rework
compared two sources — settings against the deployment's values, form codes against the published schema's
enums, each enum value stored against its CHECK — hence the rule's second half; where the other source is
outside the repository, rows stored or clients and senders deployed, the value is pinned. `test-principles`
gains *What earns a test*, and both indexes name it; `delivery-spec` rule 5 and `delivery-implementer` step 2
say it in their own words, every listed entry that earns no test returned as a question for the person;
`.claude/rules/catalogue.md` registers the fourth shared rule. The pyramid's first row pins only values that
leave the process or enter it, and `hex-test-domain` rules 11 and 13 only an enum whose values are stored,
sent or received; the catalogue's shape, already pinned by code at each raise site, loses its own test there
and in `flat-test-service-client`. Whether a stored enum's constraint accepts every member is backlog 143.

Against it: the exception is where an agent will put every such test; a guard a person decided to keep may
be what a repository asked for; about 85% of tests are of behaviour, so this removes noise, not run time.
**It worked if** an implementer declines a listed entry with the reason and the person agrees, and the next
specs built carry no such line. **Reverse by:** restoring `test-principles`, `hex-test-domain`,
`flat-test-service-client`, `delivery-spec`, `delivery-implementer.md`, `.claude/rules/catalogue.md`,
`skills/README.md` and `CONVENTIONS.md` from the parent of the commit that added this entry.

### D238 — One behaviour is asserted once, at the cheapest layer that can see it
Taken by the maintainer (2026-12-04), from backlog item 140. The pyramid said what each layer catches and
nothing said that a behaviour caught below is not asserted again above, and the family skills asked for the
repetition: `hex-test-restapi-endpoint` rule 1 wanted a test over HTTP for every code a route advertises,
*Datastore contract* rule 4 a forced driver error "on each kind of call" and `flat-test-persistence` rule 7
one "on each write and read the class has", both read by agents as on each method. In two projects 7 of 8
sampled behaviours were asserted at two or three layers; one route had 135 HTTP tests; one project had about
62, the other about 66, tests of a store failure's translation. `flat-test-entrypoint` rule 4 already forbade
a wrapper test repeating the body's and was ignored. `test-principles` now states, beside the pyramid, that a
behaviour is asserted at the cheapest layer that sees it and a layer above asserts only what it adds, and
that a mapping several subjects pass through is proven once — the instance by layer of D237's "another test
reds on it". *Datastore contract* rule 4 and `flat-test-persistence` rule 7 prove a shared translator once
for a write and once for a read, the flat rule once for the store where several classes share it
(`persistence` rule 5), the pinned constraint name and conflict path staying (rules 2 and 3); this reads
D136's "each kind of call" as kinds, and keeps D134's obligation that every public method translates, which
review checks. `hex-test-restapi-endpoint` rule 1 keeps one test per refusal the route makes itself, which no
layer below sees — a bound its own signature declares, such as the page-size ceiling, or a body part it
validates itself. Each status `hex-restapi-app`'s error handler maps is proven once for the app, in a file of
its own, `api/test_error_handler.py`, through a route that produces it: no skill held a test of that handler,
and `hex-test-app-invariants` rule 8 forbids the authenticated client a route may need. The template's `422`
test moved there, the suite map in `hex-test-integration-setup` names the file, and `hex-test-restapi-auth`
names the endpoint's own refusals. This reverses D135's one test per advertised code. The saving is in
writing and reading: endpoint tests were 85 s of 1694 s of worker time.

Decided against here: a committed snapshot of the published schema, which revisits `hex-test-app-invariants`
rule 1 and is backlog 144. Against it: D134, D135 and D136 set the present rules after review; a method that
skips the shared translator, or a route advertising a code it cannot produce, is caught by no test, only by
review; and an ignored rule shows a rule alone may not be followed — only a run shows that, the maintainer's
call. **It worked if** a suite built from the same spec is smaller and the defects planted in it are still
caught. **Reverse by:** restoring `test-principles`, `hex-test-restapi-endpoint`, `hex-restapi-app`,
`hex-test-integration-setup`, `hex-test-restapi-auth`, `flat-test-persistence`, item 140 of
`.claude/backlog.md` and D135's first line from the parent of the commit that added this entry.

### D239 — Every test runs in a check whose failure someone sees
Taken by the maintainer (2026-12-03), from backlog item 142, in its shorter form. Nothing in the catalogue
said where a test must run, and two of three cases in one team's repositories showed tests that ran
nowhere: 224 tests of a development stub the pipeline never ran, and migration tests moved out of the merge
gate into a nightly job that pointed at a deleted branch, so for six days they ran nowhere while each change
still paid for keeping them. `test-principles` now says, beside the pyramid's line on where each layer runs,
that every test runs in a check whose failure someone sees — the gate or a scheduled run, for instance — and
one no such check runs is deleted or moved into one; its description fires on moving tests out of the gate,
since that edit is to a pipeline and would not otherwise load the skill.

Decided against: the item's second half, that an instructions file names only a check that runs (the third
case was such a file). It is not about tests, no skill owns a repository's instructions file, and it would
widen the catalogue's scope.

Against it: a suite run only by hand, for a tool used by hand, can be legitimate, and the sentence leaves it
the person seeing it fail; a scheduled run is outside what a skill can see, so the rule is checkable only by
reading the pipeline. One team showed it.

**It worked if** a repository that moves tests out of the gate also shows where they run and who sees them
fail. **Reverse by:** restoring `test-principles` and item 142 of `.claude/backlog.md` from the parent of the
commit that added this entry.

### D240 — A suite that runs on parallel processes needs no rule of its own
Taken by the maintainer (2026-12-03), closing backlog item 137 with nothing changed in a skill. The item
proposed a `test-principles` reliability rule that no two processes of one run share what either may change,
and a sentence in `python-toolchain` naming the runner's parallel plugin. The evidence it gave answers it: one
service's 1775 integration tests, laid with the catalogue's fixtures, ran in 404 s on one process and 123 s on
four with no change to a test or a fixture, and another suite built with the catalogue already runs on eight.
The fixtures pass under several processes because each process starts its own containers, so no defect was
seen for the rule to answer (lens 3 question 5), and an untried speed-up is the project's choice, not a fault
of its structure. The plugin sentence fails lens 1: a library with no integration tests has no use for it.

What would break is a run whose processes share one store — a service a pipeline job provides to every
process, or the already-provisioned throwaway database of reliability rule 1 — which the study behind the
item predicted and nobody saw.

**Reopen if** a suite laid from the skills fails under several processes sharing one store. **Reverse by:**
restoring item 137 of `.claude/backlog.md` from the parent of the commit that added this entry.

### D241 — A stored enum's constraint is built from the enum, never listed twice
Taken by the maintainer (2026-12-04), from backlog item 143. `persistence` rule 11 kept a closed set as a
constraint over a text column matching the program's enum and said nothing of how the two stay matched: a
member added to the enum and not to the constraint passes every test and fails the first production write of
it. Rule 11 now has the schema the code declares build the constraint's values from the enum, never from a
second list, so a new member changes the declared constraint and the test at head that D236 added to rule 20
differs from the migrated schema until a revision widens it. No test is added. `hex-persistence`'s `TABLE.md`
shows the one expression. Rule 11 also has a revision write the values out as they stand the day it is
written, never reading them from the enum, since one that did would widen a fresh store, never a deployed one,
and pass at head; `hex-persistence`'s `REVISION.md` and `flat-persistence`'s `SETUP.md` point at it and add
that the values are written in the enum's order, since the stored definition keeps the order it was given.
That clause rests on reasoning, not a defect seen: it is rule 20's frozen baseline applied to every revision,
and without it rule 11's "never a second list" reads as forbidding the revision's list.
Both bindings now say how that test compares at all: Postgres returns `IN (…)` as `= ANY (ARRAY[…])` with
casts, so declared text against the stored definition differs on every check, and a test made to pass by
normalising the two can normalise the drift away. Both sides are read from the store, the declared tables
created in a scratch schema inside the test's rolled-back transaction; on Postgres 18 a member added to the
enum alone differed there, and a partial index's predicate compared equal.

Evidence: in the rework D237 records, two services of one team each added a test comparing every enum value
against its CHECK. No production failure was seen; the defect is silent until the first write of the member.

Decided against: one write per member of each stored enum, read back, in `hex-test-repository-contract` and
`flat-test-persistence`, the option the item proposed: N more cases for every stored enum, and holding only
against the migrated schema, never the one the code declares.

Against it: the test at head is one rule 20 asks for and no template lays, so the catch rests on a project
having written it; a project that declares no schema in code keeps one list, in its revisions, whose drift
from the enum nothing compares; the scratch-schema comparison is untried in a generated suite.
**It worked if** a member added to an enum alone reds the suite of a service built from the skills, and no
service adds a test per member. **Reverse by:** restoring `persistence`, `hex-persistence`'s `TABLE.md` and
`REVISION.md`, `hex-test-repository-contract`, `flat-persistence`'s `SETUP.md`, `flat-test-persistence` and
item 143 of `.claude/backlog.md` from the parent of the
commit that added this entry.

### D243 — A shared hook is enabled in every clone by a session hook and a README line
Taken by the maintainer (2026-12-07). D66 had `/install-commit-hook` say that `core.hooksPath` is per-clone
and ask that the command go into the repository's setup script. A repository set up by `/pyhouse:setup` is
often new and has none yet, so the line went nowhere and a colleague's clone committed unchecked; nothing
reminded whoever wrote a task runner later. Installed shared, the command now writes, in its step 3, a
`SessionStart` hook into the project's `.claude/settings.json` that sets `core.hooksPath` in the clone a
session opens, only where nothing has set it and the clone holds no hooks of its own, and otherwise prints
why it did not, and puts the one-line command where a contributor reads how to start,
in `README.md` or `CONTRIBUTING.md`, and in a setup target where one exists. A hook already installed no
longer ends the run, so running it again in a repository set up before this adds what is missing, and
`/pyhouse-git:adopt` offers it there too. A hook manager keeps its own install command, and no session hook
is written.

Evidence: of four repositories of one team with the tracked hook, three enable it from a Makefile target
someone added by hand, and in the fourth nothing enables it in a second clone (2026-12-07). The maintainer
raised it: at setup a repository may have no Makefile.

Decided against: a CI job checking every commit message of a request, which alone covers a clone that
never enabled the hook and a commit made with `--no-verify`. The maintainer judged it not needed.

Against it: a contributor who commits before opening a Claude Code session in the clone, or works without
it, still depends on reading the README; the session hook runs a command in every session of the project,
which a person trusts the project's settings to do.
**It worked if** a second clone of a repository set up after this refuses a malformed message without its
owner having run anything. **Reverse by:** restoring `/pyhouse-git:install-commit-hook`,
`/pyhouse-git:adopt`, `/pyhouse:setup` and `README.md` from the parent of the commit that added this entry.

### D244 — A question only someone else can answer gets no place of its own in the spec: backlog 134 closed unbuilt
Taken by the maintainer (2026-12-08). Item 134 proposed that `delivery-spec` rule 14 word a question only a third
party can answer so the person can send it as it stands, and mark the statements resting on it as awaiting that
answer. It was to close unbuilt if the next specs that met such a question had it sent, and what was taken
meanwhile traced, without the rule.

They did. About thirty specs were written in one team's repositories between 2026-12-01 and 2026-12-06: ten in
one session on this machine for one feature across seven repositories, the rest by another member, seen here as
files only. Two questions for the team's devops engineer came up, both while that feature was deployed: whether
file uploads had a limit, and whether a model's context size had been raised. The agent wrote them into its
deploy notes, the person asked, and the answers came back the same day. In the other member's specs, each piece
of work that waits on devops — a grant on a view, a theme installed — is written as a step for devops, with what
the service does until it is taken, such as answering 503. That is what the rule asked for, written without it.

One assumption about another system went unasked, and the rule would not have reached it. A spec of that
feature had a release take all eight of a client's proxy settings from CI variables; the CI masks a variable
only from eight characters, a port is five, so the ports could not go there. It was found while deploying and
cost a patch release that moved them into the chart's values. No one had seen it as a question, so there was
nothing to word or mark. It is a claim about another system that `delivery-spec` already has checked before any
code is written; one case is no evidence that the check needs changing.

**Reverse by:** reopening the item from its text as of the parent of this entry's commit, when a spec is
implemented on a statement that waited on someone else's answer, and nothing in it said so.

### D245 — Nothing asks that a breaking change to a published contract fail a check: backlog 144 closed unbuilt
Taken by the maintainer (2026-12-08). Item 144 proposed that, where a service's published document has consumers
outside its repository, a breaking change to it fail the gate. Its evidence was one team's two services, with no
breaking change that shipped unnoticed, and D232 asks of a rule a change adds a defect seen or a run of an agent
without it.

None was seen in the four days since, and no new service was built from the skills. Both services keep a
committed snapshot of the published document, compared by equality. A breaking-looking change came and went
within one release: a field of a response was first committed as a string and made an object before the tag. The
one change the snapshot did catch was nobody's break: a library upgrade stopped publishing a pattern on a decimal
field, the snapshot went red, and it was regenerated, which is the cost the item named.

**Reverse by:** reopening the item from its text as of the parent of this entry's commit, when a breaking change
to a published document reaches a consumer outside the repository and no check of the service went red on it.

### D246 — No `pyhouse-ops` for now: a team's CI and deploy rules live in its own repository
Taken by the maintainer (2026-12-12). The plugin D242 describes, on the unmerged branch `feat/ops-plugin`, was held
until the team whose history it was written from had answered its devops engineer's open questions. He has, and his
own CI and deploy skill, refined, now goes into that team's meta-repository as project skills: which template it
includes, where its charts live, which decisions the team took.

Installed beside it, the plugin would contradict the team in four places. `ops-deploy` asks that the deploy verify
the cluster's certificate, where the team skips it for a self-signed one; that every secret's value be checked
before it is written, where the team refused such checks as load on a shared runner; and that the package be
validated against the server before it is applied, where the team adds no step to the deploy. `ops-ci-pipeline`
asks that a release tag's pipeline enforce the checks itself, where the team runs none on a tag and keeps the rule
for people instead. An agent would then hold two instructions that disagree, and a review citing the plugin would
report the team's decisions as defects. A project skill could exempt itself only by naming the plugin's rule
numbers, which tie it to text it does not own. And D242's own case against it stands: no agent has been run without
its rules, and the one team it serves is covered by its own skills.

The branch is kept, not deleted. Its entry is numbered D242, a number `main` skipped; it keeps that number if it
lands.

**Reverse by:** merging `feat/ops-plugin` once an agent with no team skill of this kind writes a pipeline or a deploy
that repeats a defect D242 lists, or a second team asks for one. Take then only the obligations no such team
decision contradicts — publishing only from a tag, one build for every registry, a secret written in one operation,
exact versions, a required image tag, defaults that describe no environment, one source per chart — and leave the
rest out, adding an image that records the revision it was built from, which the branch does not state.

### D247 — A reviewer's search is left as it is: backlog 146 closed unbuilt
Taken by the maintainer (2026-12-12). Item 146 proposed that `change-reviewer` and `spec-reviewer` search with
`git grep`, which skips ignored files, and reach for a recursive search only on files they name. Its evidence was one
session: a reviewer's `grep -r` over a directory of a neighbouring repository printed a git-ignored file of keys whose
name `pyhouse-secrets` does not know, and the key was replaced. One leak, in one project, is not enough for a rule
D232 would accept, and the rule would cost every review a step to name a generated or untracked file the change
relies on.

**Reverse by:** reopening the item from its text as of the parent of this entry's commit, when a second reviewer's
search prints a secret from a file the hook does not know.

### D248 — The flat family keeps its name, and its skills name the layered architecture: backlog 125 closed unbuilt
Taken by the maintainer (2026-12-12). Item 125, agreed on 2026-11-23, renamed `pyhouse-flat` to `pyhouse-layered`
and every `flat-*` skill to `layered-*`, because "flat" names no architecture outside this catalogue. The maintainer's
engineering wiki confirmed the name was right: the style is the layered architecture of Richards and Ford, and the
literature sets it against the hexagonal by the direction of the dependency on the data access. `hex` stays right as
well: the family's application layer holds no business rules and nothing restricts what crosses the inner boundary,
which is the hexagonal architecture and not Martin's clean one.

The rename was dropped for its cost. An agent picks a skill by its description and a family by `architecture-choice`'s
question, neither by the name, so the rename changes nothing an agent builds. It would break every project that
carries the catalogue: one team's ten repositories name `pyhouse-flat` in their settings and the hook that checks the
installed plugins, and six files of their instructions name `flat-*` skills. The marketplace's `renames` map would
move the settings but not the hook or the instructions, and what Claude Code does with a delisted plugin left
installed is not documented. A reader still needs the term to look up, so `flat-layered` and `architecture-choice`
now name the layered architecture beside package by layer and transaction scripts, and say what tells it from the
hexagonal. D1 stands.

**Reverse by:** taking item 125 from its text as of the parent of this entry's commit, with a `renames` entry from
`pyhouse-flat` to `pyhouse-layered` in `marketplace.json`, when a person or an agent is seen to misread the family
because of its name.

### D249 — How wide a spec number is stays the project's: backlog 147 closed unbuilt
Taken by the maintainer (2026-12-13). Item 147 asked whether three digits are enough for a spec number. One project
reached spec 165 on 2026-12-12, about twenty a week since 2026-10-19, and at that rate reaches 999 in the autumn of
2027; past it, a four-digit file sorts by name between `100-` and `101-`. The catalogue sets no width:
`/pyhouse-delivery:spec` takes the numbering from the specs a repository already holds, so the width, and whether
the old files are renamed when it grows, are the project's convention, written where it records how its specs are
named. A sentence in `delivery-spec` would serve one project's count and pass no test of generality. Checking the
figures found a defect the item had not named, two specs taking the same number on parallel branches, which is
item 159.

**Reverse by:** taking item 147 from its text as of the parent of this entry's commit, when a second project is seen
to stumble on the width.

### D250 — A skill's author asks what shows a rule is needed: backlog 150 closed by `meta-skill-author` rule 17
Taken by the maintainer (2026-12-13). Item 150 asked whether `meta-skill-author` keeps a skill written outside the
catalogue general. It was loaded both times: the session that drafted `pyhouse-ops` read it four minutes before its
first skill file (2026-12-06), and the subagent that drafted a team's CI, deploy and chart skills read it before
writing (2026-12-09), though its brief asked it to take the form only. Most of what the reviews cut breaks a rule it
already states: a rule said twice, a hard stop repeating a rule, a path only some repositories have. What it did not
ask is the question D232 asks only at review. The rule review of the team draft cut rules no agent needed: a
chart layout that is the tool's own, a chart name equal to its directory by the tool's default, a deploy switch no
commit ever used, a check the server already makes, and what an agent finds in the template it includes. Rule 17
asks the author before writing, as `QUESTIONS.md` asks the reviewer: a defect seen in what an agent produced, a run
of an agent without the rule, or a decision the project or the person took against the common default, which an
agent cannot find in the files. The last ground is new, and `QUESTIONS.md` takes it too: a team's own skill exists
mostly to carry such decisions, and D246 shows what an agent does without them. A rule moved or reworded is not
added, and an edit to an existing skill that adds or widens a rule still answers the rule.

**Reverse by:** from the parent of the commit that added this entry, restoring `meta-skill-author`, `QUESTIONS.md`
and the sentence in `kickoff.md`, and item 150 from its text there.

### D251 — The catalogue stays MIT, and D3's upstream question is settled by D27: backlog 153 closed unbuilt
Taken by the maintainer (2026-12-13). Item 153 asked whether MIT stays right if the work in 152 or 154 grows into
something larger. MIT lets anyone take the catalogue into a closed product and give nothing back. Apache-2.0 adds a
patent grant that means little for skills written as text. A copyleft licence leaves unclear whether a project an
agent writes from a skill is derived from it, and companies' lawyers tend to refuse it. A source-available or
non-commercial licence stops being open source and could bar the teams the catalogue is written for. Nothing it
holds yet is worth that cost. The copyright holder can relicense later versions alone, but every version released
under MIT stays MIT, so the question is asked again before the first release of anything 152 or 154 produce, not
after it.

D3 left open that `coupling` came from `vladikk/modularity`, which is CC BY-NC-SA 4.0. D27 answered it: the skill
restates the Balanced Coupling model in its own words, credits the book, and copyright reaches a text, not a model.
A comparison on this date bears that out. Against that repository's four skills as they stand now, `coupling` as
first committed and as it is today share 2 runs of eight words out of about 2,800, both of them the model's own
terms. The earlier upstream text was not available to compare. D27's suggested note to the author asking
permission stays the maintainer's to send or not, and blocks nothing.

**Reverse by:** changing `LICENSE`, the `license` field of every plugin manifest and the README's licence section
in the release that first ships under another licence, when something 152 or 154 produce is worth protecting.

### D252 — `coupling` rewritten from the books in the engineering wiki: backlog 160 done
Taken by the maintainer (2026-12-13). `coupling` was first written from one repository of Khononov's skills,
licensed CC BY-NC-SA 4.0 (D3, D27, D251). It is now written from the maintainer's engineering wiki: his book, with
Constantine and Yourdon's module coupling and connascence placed against it. The section order, the nine rules and
the hard stops stay; the wording is new throughout, and on 2026-12-13 it shared no run of eight words with that
repository's skills or with the wiki's pages. The model stays his, credited to the book and his site.

Where the old text disagreed with the book, the book's reading was taken, each a correction of a rule already there
and not a rule added (`meta-skill-author` rule 17): the unbalanced corners are local and global complexity;
unrelated code kept close is moved apart, where the old text said merge or split; a queue loosens runtime coupling
and leaves the knowledge as strong; a commit log misreads in two ways, churn from fixes and a core too tangled to
touch; knowledge flows from the side depended on, not from the side called. One point the book makes, that a
component takes on the volatility of what it is coupled to, was drafted and taken out again: no session shows an
agent getting it wrong. A contract is a type declared for the integration, so a response schema declared apart from
the entity it mirrors, as `hex-restapi-schema` writes it, stays one.

**Reverse by:** restoring `coupling` and the one line of `architecture-choice` from the parent of the commit that
added this entry.

### D253 — Nothing that designs loads `coupling`; it waits on the design approach: backlog 161 closed
Taken by the maintainer (2026-12-13). Item 161 asked whether `coupling` is loaded and whether it changes a decision.
This machine's transcripts from 2026-10-12 to 2026-12-12, counted without a model, hold 198 sessions in projects.
`coupling` was loaded seven times, each by an implementer in one repository, inside a batch of ten to fifteen
skills its instructions load before any code ("every skill whose description matches"); none of the seven
agents used its terms afterwards in what it wrote or edited. No person's session loaded it. Thirteen sessions
asked about a boundary, almost all in a meta-repository that loads no Python skill; three decided one, and none
loaded it. One of them is the skill's own question: a proxy gateway proposed as a separate service, with no
skill loaded, and withdrawn the next day for settings in each service and a table in the host. Whether
`coupling` would have changed it is not known without a run. The loading measurement's prompts ask no boundary
question, so it could not have shown this either.

The skill is not the defect: what decides boundaries never reaches it, because nothing in the catalogue
designs. It stays as it is, and item 154, an approach to designing a system, takes it in: a skill or an agent
that designs loads `coupling`, and the proxy gateway is the first session it replays.

**Reverse by:** taking item 161 from its text as of the parent of this entry's commit, and removing the
paragraph on `coupling` from item 154.

### D254 — A spec's key names one spec on the mainline, and the change that lands second renumbers: backlog 159 done
Taken by the maintainer (2026-12-13). Item 159 asked how often two specs take the same key on parallel branches,
and what it costs. Across one team's repositories, five times between 2026-11-27 and 2026-12-05, in two
repositories and by two authors: four were found before the merge and renumbered by hand, a commit each, one of
them in the middle of merging the mainline into the branch; one reached the mainline, two specs under one number
added on two branches an hour and a half apart and landed three hours apart. Git saw no conflict, since the two
files have different names. No session on record read the wrong spec. What decided it: an agent that found a
later collision before its merge left it as it was, and gave the one on the mainline as the reason. The
duplicate had become a precedent.

A check when the key is taken cannot see a branch that is not pushed, or is on another machine; one of the four
was that. What reaches is the mainline as it stands when the change lands, and the defect seen was an agent's
reading of it, not a missing check. So `delivery-spec` rule 11 says a key names one spec on the mainline, the
change that lands later changes the key and its own references, and a duplicate already there is no precedent.
A step in `/pyhouse-delivery:implement` that read the mainline at hand-over and renumbered was written and
dropped after review: it ran before the person lands the change, so two branches that both passed it still
landed under one key, and against a spec already landed under the same key it renumbered the one that landed
first. Making it right took a condition, a reminder at landing and a clause in `/pyhouse-delivery:spec`, three
places of mechanism for a collision that cost a commit each. The key's form stays the project's (D249). The
description of `delivery-spec` is unchanged: the skill fires on any spec already, and the clause would have
pushed it past the 1,536 characters at which it is cut.

**Reverse by:** deleting the key's clause from the bold lead of `delivery-spec` rule 11 and its last two
sentences, and taking item 159 from its text as of the parent of this entry's commit.

### D255 — A comment in a file no Python skill reaches is the project's to govern: backlog 148 closed unbuilt
Taken by the maintainer (2026-12-13). Item 148 asked why agents write blocks of comment in every kind of file, and
whether the catalogue can reach them. The transcripts from 2026-10-12, counted without a model, hold every write or
edit an agent made with three or more lines of comment in a row, and whether `python-style` was loaded before it in
that session or its parent; an edit's text may carry lines that were already there, so the counts are an upper bound.
Infrastructure and other non-Python files (shell, YAML, SQL, protobuf, a makefile) took 75 such blocks, three of them
with the skill loaded: two scripts in a scratch directory, and one header of three lines in a chart's values in a
Python repository. Python took 40: the 18 written with the skill loaded are all section banners in tests, which
`python-style` *Comments* allows, and the 22 others are scripts in repositories that load no Python skill. No block
in Python source was written with the skill loaded. Frontend code took 154, with no Python skill anywhere near it,
and is item 157's evidence. The case the item quotes, a grant in a database's chart values with three lines of
comment, was written from a meta-repository's sessions, which load no Python skill.

The rule is not the defect: `python-style` already holds every file a project writes by hand to one short line of
why, and an agent that loaded it kept to it. What is missing is the rule where those sessions read. A skill fires on
the work its description names, not on any file written, and no language-free plugin owns how a file is commented; a
rule meant for every file written belongs in what every session loads, the project's own `CLAUDE.md`. That line is
the project's to add. The architecture test one project kept against a block of comment checked Python files only,
and was deleted on 2026-12-02 as a style check; with the skill loaded no source block followed, so nothing argues for
restoring it. Whether a language-free plugin should own the rule waits on item 157, which reopens the split of the
language-free plugins.

**Reverse by:** taking item 148 from its text as of the parent of this entry's commit, when a session with the
project's line in its `CLAUDE.md` still writes the block, or when 157 settles where a rule for every language lives.

### D256 — No experiment on how long a task takes: backlog 156 closed unbuilt
Taken by the maintainer (2026-12-13). Item 156 asked whether two months of this machine's transcripts, each task's
size and kind paired with the time it took, predict a task's duration well enough to teach an agent to estimate it.
Two counts made without a model before any work stopped it. Claude Code keeps transcripts for 30 days unless
`cleanupPeriodDays` is raised, and it was not, so 259 sessions from 2026-11-13 were on disk, not two months. A search
of them for a request to estimate and for an agent's estimate found about 20 sessions, most in one repository: too
few pairs of estimate and outcome to say whether anything predicts better than the agent. The maintainer, who had
expected the experiment might fail, judged it not worth building on that.

**Reverse by:** taking item 156 from its text as of the parent of this entry's commit, once `cleanupPeriodDays` keeps
long enough a period, or once estimates are asked for often enough that their outcomes can be counted.

### D257 — Loop engineering adds nothing delivery lacks: backlog 145 closed unbuilt
Taken by the maintainer (2026-12-13). Item 145 asked what "loop engineering", the recent name for designing the loop
that runs an agent again and again toward a goal, would add to delivery's loop. The sources were read: the coining
blog post and its follow-up, a vendor overview, a short course, the one paper on it and the technique it grew from;
the lab's review of 2026-12-13 holds them. They agree on the five properties the item listed and measured none of
their benefit: the paper counts how often such loops appear in public repositories and says itself that systematic
evidence of benefit is missing.

Delivery has three of the five within one spec: a stop a machine checks (a full gate run at most three times, one
review, one recheck), a check by an agent that wrote none of the work, and a cap on cost (D192). Two outside
accounts hold the same caps: two rounds of CI and then a person, and three rounds of a failing check and then a
person. It lacks the other two, a trigger and state kept outside the context, and their absence cost nothing
within a spec: a spec is started by a person, and its state is its file, its status and its commits. What the
run of 53 specs on record paid for lay around delivery, not in it: the whole system was not checked end to end
before the major tag, and half the orchestrating session's rules lived only in its context. Both belong to the
orchestration a project keeps for itself (D258). Running several
implementations at once, which D192 dropped until one at a time proves too slow, is not reopened: that run went in
three lanes over `/implement` unchanged, and what serialised them was the project's chain of migrations, not
delivery.

**Reverse by:** taking item 145 from its text as of the parent of this entry's commit, when a session on record
shows one of the five properties missing within a single spec and what that cost.

### D258 — Autonomous practice belongs to the project's orchestration, not the catalogue: backlog 152 closed
Taken by the maintainer (2026-12-13). Item 152 asked how teams now build software with autonomous agents, so that
work runs on its own and interrupts the person only for serious questions. The sources read are in the lab's review
of 2026-12-13: software factories, an issue tracker's design for agents, long autonomous runs reported by several
companies, and the blog of the Claude Code team. None measures messages to the person per task or defects after the
merge; the strongest numbers are one company's reverts and one vendor's count of interruptions across its sessions.

Four practices are missing from the team's approach at a cost a session shows: an end-to-end check of the whole
system every few specs and always before a major tag; the orchestrating session's standing rules in a file rather
than its context; consents, access and known breakages written down before the start; and state derived from git
and the specs' status rather than written by hand. A fifth, following each push's pipeline to its end, the team
adopted on 2026-12-09. All four are orchestration across specs and repositories, which lives in the project's own
meta-repository; none is a rule for writing Python or for delivering one change. Practices with no cost on record
are not taken: scenarios hidden from the writing agent, twins of outside services, scheduled clean-up, merging
without a person, and a classifier that decides which change needs one.

The maintainer wants the approach described so that a new project can start from it. A plugin or a template for the
meta-repository still waits on a second one (the lab's study of 2026-11-29): with one, it would copy one
application's layout *(superseded by D276: written from one, and checked on two systems unlike it)*. How applications and systems are designed is item 154.

**Reverse by:** taking item 152 from its text as of the parent of this entry's commit, when a second project starts
from the approach, or when a session shows a practice above costing work inside the catalogue's scope.

### D259 — No rule on when an agent draws a diagram: backlog 155 closed unbuilt
Taken by the maintainer (2026-12-13). Item 155 asked which kinds of diagram serve which purpose, which notations
render wherever the team reads, and whether an agent should be told when to draw one and in which notation. The
lab's review of 2026-12-13 holds the sources, a count of five weeks of the team's sessions and the diagrams in its
repositories.

No rule has a ground `meta-skill-author` rule 17 accepts. Nobody asked for a diagram in those weeks. Of about 34
times a person said an explanation was hard to follow, about 9 concerned a structure or an order a picture could
show; most were a question buried in long text or missing context, which is how a question is framed, not whether
it is drawn. The diagrams agents drew unprompted, ten in chat, were plain text and were taken well. Where an agent
draws, it already picks what renders: text art in a terminal, Mermaid in a file.

What was found goes to the items whose work produces diagrams. Mermaid is the one text notation that renders with no
setup on GitHub, on the team's self-managed GitLab, in VS Code's preview and chat, and in the Claude Code extension
for VS Code; a terminal shows its source. A diagram that passed a local renderer once broke on the GitLab host and
came out too wide to read, so one committed to a file is checked with the host's renderer. The books agree that a
diagram shows what one question turns on, not the whole system. Both points are now in items 154 and 158.

**Reverse by:** taking item 155 from its text as of the parent of this entry's commit, when people ask for a
diagram, or fail twice to follow an order or a structure that prose explained, or when item 154 produces design
files with diagrams in them.

### D260 — The gate holds fast tests, a costly process starts once, and no test checks another owner's files: backlog 149 done
**Another owner's file narrowed by D277**: a change to that file itself has its check as the spec's entry.
Taken by the maintainer (2026-12-14), from backlog item 149. Four reviewers read the test skills beside the
maintainer's audits of one team's suites and the testing books in his engineering wiki; two others, who wrote none
of the findings, tried to refute each. The maintainer approved seven points, with the verifiers' corrections:

- `test-principles`, *Fixture scope rules*: a process the suite starts — a server, a runtime's test server — is
  session-scoped, once per test process where the runner splits the suite. A test takes one of its own only where
  it asserts what the process does as it starts, counts or reads what one process holds, or changes the process's
  environment or its state. `hex-test-restapi-endpoint` keeps a live server under `## Other bindings` only for
  what a started process alone shows and points there; it no longer offers a framework's synchronous test client,
  which runs the app on a loop of its own. The flat family gets nothing: the rule reaches it from
  `test-principles`.
- `test-principles`, the pyramid: a layer's budget is what admits a test to the gate, which holds only fast,
  reliable tests; one far past its budget is first made cheaper, then moved to a scheduled run, never deleted for
  its cost alone. D239's sentence stands as it was. The mark that moves it selects the run, not the layer, and
  reliability rule 7 says so. *A defect's test*: a defect of resources gets its regression test, on the smallest
  input that shows it, in the scheduled run where even that takes minutes; "at production volume" leaves the list
  of what no test reaches, there and in `delivery-spec` rule 2, the two copies of the shared rule still agreeing.
- `test-principles`, *What earns a test*: no test for what the program does not read or another owner holds — a
  deployment's values, a pipeline's file, alert rules — and the configuration the program reads is checked by the
  program at start (`python-settings` rule 13). A text the program reads and the repository holds is compared
  with its other source: a shipped data file through the program's own loader, a code against the published
  schema, an enum against its constraint. `delivery-spec` rule 5 and `delivery-implementer` step 2 say it in
  their own words, naming no Python skill, and `.claude/rules/catalogue.md` registers the fourth shared rule with
  it.
- `test-principles` AAA rule 3: every outcome of one act is asserted in the one test that runs it; a second test
  repeating the arrangement and the act for another outcome is not written. Two acts remain two tests.
  `flat-test-entrypoint`'s template merges its "records" and "reports" tests into one, and its rule 3 points
  there.
- `test-principles`, the pyramid's surface-invariant row: the anonymous and untrusted-caller probe is named as
  `hex-test-restapi-auth`'s, as `hex-test-app-invariants` says, and no route test repeats it.
- `hex-test-domain`: rule 13, a test that an unknown value is refused, is deleted with its template lines — the
  standard library's behaviour, which rule 3 already forbids testing — and rules 14–19 become 13–18. Rule 11 pins
  an enum's members only where no other test reds on a changed value: not a stored enum whose constraint the
  schema builds from it, where the suite has the test at head `persistence` rule 20 asks for, nor one whose every
  member an endpoint test sends or asserts by its literal. The template's example enum is sent, not stored.
- Small ones. `hex-test-application-handler` and its `FAKES.md` drop the fake's `updated` call record: the fake
  copies on write and on read, so the read-back alone reds a handler that mutates and never persists, and the
  record would red on a legitimate rework. `hex-test-app-invariants` drops `test_app_constructs.py` where the app
  publishes a document, since the walk's non-empty test builds the same app and forces the same document; a
  framework that generates none keeps it, and D137's smoke for a service with no HTTP entrypoint stands.
  `flat-test-entrypoint` grounds its idempotence test in what the repository's upsert test cannot catch, and
  `flat-test-service-client` proves its one status arm with one status, as D238 asks of a mapping.

The evidence, from one team's suites, all written by agents that load the catalogue. In one suite every route test
started an HTTP process of its own: 611 tests, two thirds of the integration job's time, 8–11 s a start; one
process per test process took the pipeline's median from 76 to 40 minutes, with two other changes beside it. A
memory regression test on the deployment's numbers ran about 170 s on every push, and 13 tests over the whole
shipped data took about 229 s before they were folded into one of 25–30 s; the maintainer deleted the first, and
asked that a gate stay fast, since a slow gate is run less often and lets more defects through. In one merge he
deleted 95 test functions (139 cases, 2652 lines) of deployment, chart and alert tests that reddened on every edit
the devops engineer made to files the service does not ship, six days after D237 had kept part of them; about 118
functions of such tests went between 2026-12-05 and 12-09. In one repository's 447 integration tests a run was
repeated only to assert another of its outcomes 7 to 25 times, by how strictly a repeat is matched, a pattern the
template's own pair of tests taught. 48 per-route tests of an anonymous caller stood where no probe existed and no
route was tried with an untrusted credential. Seven enum tests, in four files three of which had the template's
form, were deleted from one service, each enum already checked elsewhere or never crossing the edge.
`test-principles` was loaded about 200 times in the period, most hex test skills never, so a rule meant to reach
generation is stated there.

The books: *Software Engineering at Google*, ch. 11 on test size, ch. 14 on configuration and larger tests, ch. 23
on admitting only fast, reliable tests before a merge; *Continuous Delivery*, p. 117 on a smoke test after a deploy
and p. 273 on a program refusing a bad configuration at start; the SRE book, 2nd ed., ch. 14, on checking
configuration where it lives; Khorikov, ch. 3, on one unit of behaviour asserted with all its outcomes; Fowler,
*Refactoring*, on a fixture shared where setting it up is expensive and no test changes it.

The maintainer's three positions (2026-12-14): a shipped data file is code's other source, owned by the same team
in the same repository, so a fast test passing each file through the program's loader stays, and a slow test over
all of them leaves the gate; a defect of resources gets its test, but no gate runs one for minutes; and what
another owner holds or the program does not read — a chart, a pipeline, alert rules — is not the service's to test,
so both of D237's configuration examples in `test-principles` go. That reverses the part of D237 that kept such
tests by its criterion — the deployment's values, a deploy that must not roll back, a secret never overwritten, an
alert's metric name — whose counts the deletions six days later contradicted; the criterion itself, silent or loud,
stands.

The `python-style` allowance for a section banner in tests was examined and holds: the 18 blocks D255 counted
retell the tests below them, which the allowance already excludes, and the one-line labels of a group in the same
suites are its own form.

Decided against: that a handler test leave untested the refusals it lets through from its port — no evidence, it
undoes D141, and a handler swallowing an absent row reds no other test; a new hard stop against a per-route
anonymous test in `hex-test-restapi-endpoint` — the rule is there and was not loaded; one round trip for each store
add-on's reset — D235's reliability rule 2 already says it; dropping the repository contract's sentence on a
database of its own under a parallel run — it serves the already-provisioned store D240 names; an obligation in
`flat-test-entrypoint` that an engine's test environment start once — *Fixture scope rules* covers it; a sentence
there against waiting out a timeout — reliability rule 3 states it; "each branch is a test" in
`flat-test-service-client` — a rule with no case behind it; withdrawing the test-banner allowance — the maintainer
keeps it.

Against it: a test moved to a scheduled run is found to fail later, and a mark that moves it can hide a slow test
from the gate for good; a shared process carries what one test leaves in it to the next, and the exceptions are
only the cases named; the count of repeated runs depends on how a repeat is matched; rule 11's narrowing rests on a
test at head no template lays (D241); every case is one team's.

**It worked if** a suite generated or pruned by these rules runs in less time on the runner and catches what the
old one caught. **Reverse by:** removing the line under D237's heading, and restoring `test-principles`,
`delivery-spec`, `delivery-implementer.md`, `.claude/rules/catalogue.md`, `hex-test-domain`,
`hex-test-application-handler` and its `FAKES.md`, `hex-test-app-invariants`, `hex-test-restapi-endpoint`,
`flat-test-entrypoint`, `flat-test-service-client`, `skills/README.md`, `CONVENTIONS.md` and `.claude/backlog.md`
(item 149, and the book check items 151, 154 and 158 cite) from the parent of the first of this change's commits,
the one that rewrote `test-principles`.

### D261 — A test file's owning skill is loaded before the test is written: backlog 164 done
Taken by the maintainer (2026-12-15), from backlog item 164. In one team's hexagonal service, whose suite broke rules
only the hex test skills state, agents wrote the tests with `test-principles` loaded and the skill that owns the
file not. The transcripts on the maintainer's machine, 2026-11-16 to 12-14, show two causes:

- The skill listing overran its budget. That repository set `skillListingBudgetFraction` only on 2026-12-07; before
  then none of the eight `hex-test-*` skills carried its description in any of 833 initial listings, while
  `test-principles` carried it in all of them. Claude Code keeps the descriptions of the skills invoked most, so a
  skill never loaded stays undescribed and is not loaded. All 21 agents that wrote the hex service's tests ran
  before that date; 18 loaded `test-principles`, one a hex test skill. D205's step answers this cause. D178's
  finding, which D205 kept, that which skill loads does not depend on the budget, held for D178's prompts and does
  not hold for a skill never invoked; `meta-skill-author`'s *Length* now states the second, in place of the first.
- Nothing the agent acted on named the owner. `delivery-implementer`, which ran 19 of the 21, names
  `test-principles` by name. `test-principles` names every family test skill in its pyramid's Bindings column,
  but its neighbour list named three, and one agent of 18 went on to an owner. A described skill is not enough
  either: the flat test skills, partly described before 2026-12-07 and always after, were loaded by about 7 of 50
  agents writing flat tests before and 3 of 21 after.

So `delivery-implementer`'s *Before any step* step 3 now loads, before a test file is written or changed, the
installed skill the project's test rules name for its kind, where they name one; it sits there and not in build
step 2 because a fix's regression test and the fix round write tests too. It names `test-principles` only where
installed, as the plugin's other rules do. `test-principles`' neighbour list routes each kind of test file to its
owner, grouped by family — a flat service's HTTP route to `flat-test-entrypoint`, never to the hex endpoint skill —
and says that in a project of neither family no skill owns the file.

Not done: moving the owner skills' rules into `test-principles`, which item 164 named as the other way. D260 had
just moved the two that mattered most — a process per test, and the probe of every route — or named their owner
there. Not measured: whether the implementer now loads the owners; the hex service's tests are mostly written on
another machine since 2026-12-07.

**It worked if** the next count shows the owning family test skill loaded by agents that write a family service's
tests, the hex one included.

**Reverse by:** restoring `delivery-implementer.md`'s step 3 and `test-principles`' *When to use vs. neighbours*
from the parent of this change's first commit, and item 164 in `.claude/backlog.md`.

### D262 — No rule on fixture cost beyond D260's: backlog 165 closed unbuilt
Taken by the maintainer (2026-12-15). Item 165 listed the costs D260's review found a suite may pay per test or per
process, none measured. They were timed on the team's one hex service and one flat service, in one test process,
with each fixture's own setup and teardown timed by name and each costly step benchmarked alone. Building the
dependency container or the app per test took 3–4 ms; flushing a key-value store, microseconds; migrating up, down
and up again in every worker added about a second over one upgrade, and the hex round trip about two seconds a run
on a chain of 91 revisions; starting the migration tool as a subprocess, a fifth of a second; cloning a migrated
template database instead of migrating saved under a second a worker. The dearest, an operation walk that rebuilds
the OpenAPI document per case, came to about 15 seconds of CPU a run for 68 operations, and neither service has one.
Every item fell under the item's own close condition: milliseconds a test, seconds a run.

The larger costs found were outside the list: a signing key generated per test by one service's fake identity
provider, about an eighth of its integration run, and the table wipe after each test, about a twelfth in both. The
first is one service's choice, with no catalogue template behind it, and was left as a note in the lab; the second
is the cost an earlier study already cut. Neither is a defect an agent was seen to make for want of a rule.

**Reverse by:** taking item 165 from its text as of the parent of this entry's commit, once a suite laid by the
skills is seen to spend minutes a run, or seconds a test, on a fixture a skill's template lays.

### D263 — How a service's documentation is written and kept true goes to the team's convention: backlog 158 closed unbuilt
Taken by the maintainer (2026-12-15). Item 158 asked how a service's documentation is written, kept and divided so
it stays true, the team's being hard to maintain and quick to go stale. The research read the established approaches
— *Software Engineering at Google* ch. 10, Evans, Martraire's *Living Documentation*, *Docs for Developers*, Diátaxis,
C4 and arc42 — and held them against the team's repositories. The largest documents restated the code by hand, an
API listing and a page list of two to three thousand lines each and component descriptions with tables of constants
that fell behind the code, and decisions sat in single files of thousands of lines that agents found by searching and
read as today's design.

What came of it is one test, Martraire's: a document is trusted only where something keeps it true — the code
produces it or a test compares it with its source, it is dated history that is never edited, or it is short, owned
and holds nothing that changes often. From it: reference comes from the code and is never retold; one explanation per
service, of how and why, in a few pages; decisions as ADRs, and the files of decisions written before them taken out
of the tree rather than archived beside the code; how-tos only for what is not automated; another repository's fact
pointed at, not copied. It is written in the team's meta-repository's documentation convention, not the catalogue:
the form of a team's documents is its own agreement, not a rule of Python code, and like D258's practices it belongs
to the project's orchestration.

A pilot on one service showed what the convention cannot carry alone. The agent that rewrote the documentation
checked each statement as it wrote, yet an agent that had not written it, reading every statement against the code,
found six of about 120 wrong and eighteen overstated, most of them guarantees — «never», «once», «only» — the code did
not enforce. The team's run over its other repositories puts that independent check in its prompt. The catalogue
gains nothing from it now: `/pyhouse-delivery:change-review` already finds documentation that restates a value a
change altered.

**Reverse by:** taking item 158 from `.claude/backlog.md` as of the parent of this entry's commit, once a second
project needs the same documentation rules (then with 162's meta-repository base), or once agents with the catalogue
installed are seen writing documentation that restates the code.

### D264 — Designing a system needs no plugin, skill or agent of the catalogue: backlog 154 closed unbuilt
Taken by the maintainer (2026-12-16). Item 154 asked for an approach to designing an application or a system
before its specs — agents or skills that work a design through with the person and query the engineering wiki, so
that choices rest on books rather than on the model's defaults. The earlier idea it named was not the catalogue's:
a lead-architect command with researcher, designer, critic and diagrammer agents lived in one service's repository
for six weeks, recorded that service's first decisions, and was removed as tuned to that first design — the
pipeline, the stack and the checklist were written into it. The team's meta-repository has since written its own
order for a design: a proposed decision record whose every fact about today's system is checked, read by an agent
that did not write it, the specs drafted against it before the person accepts it.

The design sessions on record (2026-11-16 to 12-15, about a seventh of one person's turns) held 14 corrections. Two
were model defaults a book or `coupling` would have caught — a record's settings stored whole in a document column,
and a provider order written into every service's configuration — and one more weakly; eight were the people's
priorities and constraints, three facts the agent had not checked. The stalls were questions the person could not
follow and requirements passed on second-hand. A replay of the provider decision, as of its date, with and without
`coupling` and the wiki (three Opus runs of the eight planned; the rest stopped for cost) came to the same design in
every run, repeated neither mistake of the original session, and missed the design the team chose for the same
reason in every run: an unchecked assumption about what an existing service passes on, not an argument about
coupling.

So nothing is built. The approach is the wiki itself, which a person connects through their own instructions file
as its README describes, so that an agent searches it before a choice of schema, boundary or messaging and names the
page it rested on; where its pages answer a design question, a data model's included, it states the books' rule,
and it says little about a given stack's own operation. The design's order stays the meta-repository's. `coupling`
stays as it is: no item waits on it now, and nothing is decided here about removing it. Diagrams keep D259's
conditions.

**It worked if** a decision a later retro reads names a wiki page whose argument changed it.

**Reverse by:** taking item 154 from `.claude/backlog.md` as of the parent of this entry's commit, once design
sessions with the wiki connected still show model defaults a book states, or once a second project's design needs
the same order the team's meta-repository wrote for its own.

### D265 — What the books corrected in the universal skills without a run, first pass of backlog 151
Taken by the maintainer (2026-12-22). Fifteen universal skills — the test skills excepted, reworked in D260 — were
read against twenty-six books on data systems, messaging, reliability, architecture, code design and delivery, one
reader per group of skills, each candidate then put to a reader who had not written it and tried to refute it
against the skills, this file and the books' text. Of 33 candidates 7 were refuted, mostly as already stated or
already decided (D166, D252). What changed now is only what the files themselves show to be wrong, with no run:

- Three templates that log a stopped failure at `error` attach the exception, so the cause `from exc` chains
  reaches a reader (*Observability Engineering*, ch. 6, "Errors"): `hex-restapi-app`, `flat-entrypoint`'s
  `HTTP.md` and `python-cli`, which logged code and context alone, as `hex-application` already asks of a side
  effect's event. `python-cli` logs an expected failure at `warning` with none, since a traceback on a
  terminal reads as a bug. `python-logging` states no new rule for it: attaching the exception is what an
  agent does by default, and only the templates taught otherwise. It does gain the ban on a frame's local
  values in a rendered traceback, which both of `structlog`'s renderings print by default — D150's way a
  secret is printed.
- `python-versioning` rule 15 named the declared surface where its twin in `/release-notes` names what a user can
  observe; the rule is worded as its twin (*Software Engineering at Google*, ch. 1, "Hyrum's Law").
- `at-least-once-delivery` rule 3 forbade any value that did not come from the unit, against rule 4 and a worker
  that stores a model's answer; a value a redelivery would compute differently is written once under the
  unit's key and kept, and only the source's current state is overwritten, under rule 4 (*Streaming Systems*,
  ch. 5, "Addressing Determinism").
- Five sentences that read wrongly: `exception-catalog` rule 10's fallback as leave to catch `Exception`
  (*Effective Python*, Item 83), and `hex-capability-adapter` rule 8 the same way; `python-versioning` rule 13's
  consumer choosing a release, for a dependant through a workspace edge (*Software Engineering at Google*,
  ch. 16); `coupling` rule 7 against its own balance rule (*Balancing Coupling*, ch. 11);
  `architecture-choice`'s waiting being cheap (*Clean Architecture*, ch. 25).

What would add an obligation was run first, under `meta-skill-author` rule 17: eight Opus runs with the catalogue
installed, two a candidate, showed no defect, so none of these is written. A library and a three-command CLI tool
came out as modules of at most 124 lines, each split by what it knows (one responsibility per module); a limit of
open tasks per project locked the project's row before counting (write skew over a set of rows); a consumer told to
take twenty messages at a time committed its offset only once the whole batch was handled (an offset past a unit
still in hand). A compatible change to what outlives a deploy — a record stored whole, a queued message, a response
body — is not run: it needs a project whose data or queue already holds the older shape. Three are the maintainer's
questions: whether the no-comment default covers a public interface's
docstring, whether an image records its revision or CI does, and how compensation treats cancellation. The
candidates, the verdicts and what was dropped are kept in the lab.

**Reverse by:** reverting the commits this entry's branch carries, from the parent of its merge.

### D266 — What the books corrected in the family skills without a run, second pass of backlog 151
Taken by the maintainer (2026-12-22). The `pyhouse-hex` and `pyhouse-flat` skills — the test skills excepted,
reworked in D260 — were read against books on domain-driven design, application architecture, data systems,
API design, security, reliability, messaging, streams and data pipelines, one reader per group of skills, each
candidate then put to a reader who had not written it and tried to refute it against the skills, this file,
the books' text and, where behaviour decides, a run of the code. Of 33 candidates 2 were refuted, one as
reversing D126's unit of work over several aggregates. What changed now is only what the files themselves
show to be wrong, with no run:

- An entity's invariants hold after every change, not only at construction: `hex-domain-model` Entity rule 3
  said "checked at construction", and `hex-application` Command handler rule 2 told a handler to mutate the
  entity, while assigning a dataclass field skips `__post_init__` and the update template uses `replace` for
  exactly that reason. A change goes through the constructor again or an entity method that re-runs the
  constructor's one check (*Secure by Design*, ch. 6; Evans, ch. 6, "Aggregates").
- `hex-application` Compensation rule 3 said catching `Exception` runs the undo whatever the cause, false for a
  cancellation. The template's `except Exception` stays: a cancellation can land after the store write has
  committed, when an undo would delete what the stored record refers to, and under anyio an unshielded undo is
  cancelled at its first await. Like a crash, it propagates and leaves the external write behind; a probe of
  nine cancellation cases under asyncio and anyio showed it. This answers D265's open question on how
  compensation treats cancellation (*Microservices Patterns*, ch. 4, "pivot transaction").
- `hex-persistence`'s translator reported a data exception, SQLSTATE class 22, as the store unavailable, since
  SQLAlchemy's asyncpg adapter raises it as a `DataError`, not an `IntegrityError`; a value past a column's
  range or a NUL byte in text answered 5xx. It is now the catalogue's validation class, as
  `flat-persistence` already treats it. Shown against Postgres 17, not by a book.
- `flat-layered`'s import table let no framework wrapper import data access, against its own data-access row
  and `flat-entrypoint`'s `HTTP.md`; the wrapper imports data-access and client packages to type what it hands
  a work unit and calls nothing on them (*Fundamentals of Software Architecture*, ch. 10).
- Sentences that read wrongly: the tunable value object cited value-object rules on methods and field
  types that do not exist (Evans, ch. 10); an entity was "a thing with a UUID", where `hex-application`
  Command handler rule 1 allows a natural key (Evans, ch. 5); `hex-conventions` block C and `hex-wiring`
  called subdomains sharing one model bounded contexts (Evans, ch. 14); the sort enum's lowercase values are
  the token a caller of the list read sends, the wire format Enum rule 2 allows for.

Not written, because each would add an obligation and none has been run under `meta-skill-author` rule 17:
a request string or list with no domain bound getting one at first publication, one retry level where the
trigger already retries with a client's built-in retry counted, a vendor SDK's timeout and retries set from
settings, a scheduled run taking its period as an argument, overlap and catch-up wherever a schedule is
declared, and a child-only write advancing its aggregate root's version, which P1's clean run in D265 makes
unlikely to show. The weaker candidates are recorded only. The candidates, the verdicts and what was dropped
are kept in the lab.

Five of them were then run, ten Opus runs, two per candidate, without the rule (the lab's
`experiments/2026-12-22-family-candidates-filter-five/`). A request field with no bound showed the defect in 2
of 2: an agent with the schema and endpoint skills loaded wrote a create request with a text field and a tag
list and bounded neither the text's length, the number of tags nor a tag's length, though the starting
project's own request bodies were unbounded too, so it may have followed the project. That rule is earned and
written in `hex-restapi-schema` rule 5, with rule 4 no longer forbidding a ceiling the domain does not state. A vendor SDK left at its defaults showed it
only for the S3 client, in 2 of 2, so the rule as stated is not earned. The period taken as an argument showed
it in 1 of 2, and two more runs were made to decide it (the same experiment, `run2` and `run4`): asked for a nightly job that aggregates yesterday's orders
from Postgres into a daily sales table, with `flat-entrypoint` loaded, 3 of the 4 runs read `datetime.now` in
`__main__` with no way to pass the day, so a missed night cannot be caught up; the one clean run loaded `python-cli`
and added a date option. It is earned and written as `flat-entrypoint` rule 17: the period is an argument of the run,
worked out for each run as its default — from the time the scheduler gives where it gives one, and the time the
run starts where it does not — and the work never reads the clock to choose it (*Fundamentals of Data Engineering*, ch. 5; *Streaming Systems*, ch. 1). Schedule overlap, 0 of 2,
and retry layers, 0 of 2, are not earned.

What the two passes left open besides is closed here without a rule. No allowance is added for a public interface's
docstring, and `python-style` stays as it is: no defect was seen, none was run, and an allowance would invite the comment-heavy
code the catalogue exists to stop, since in a service nearly every function is called from another module (*A
Philosophy of Software Design*, §12.1, §13.5; *Effective Python*, Item 118); it reopens if a shared interface ships
with its failure mode undocumented. An image recording the revision it was built from is the build's job: the value
exists only once the build invocation passes it, and D246 keeps CI outside the catalogue, so it is added to
D246's reverse condition as an obligation to write, not one to take from the branch (*Continuous Delivery*, ch. 6). That a value the code can choose itself is not a setting, which
D265 left unrecorded, is closed too, with no defect seen and none run. The vendor SDK candidate's narrow form, an
explicit timeout on every network client, is not earned: in 2 of 2 runs the agent set the LLM client's timeout
itself, and only the object-store client kept its library defaults, which are bounded. The compatible change to
what outlives a deploy stays open until a fixture's store or queue already holds the older shape. The sixth
candidate, a child write advancing its aggregate root's version, is closed unrun as not earned: it is weak, the
same as P1, whose run in the first pass was clean; it reopens if a run shows a child write leaving the root's
version unchanged.

**Reverse by:** reverting the commits this entry's branch carries, from the parent of its merge.

### D267 — An update to a record stored whole keeps the fields it does not know, and the book review closes
Taken by the maintainer (2026-12-24). D265 and D266 left one candidate open, the compatible change to what outlives a
deploy, until a project existed whose store or queue already holds the older shape. Two were written, and four Opus
runs made on them without the rule (the lab's `experiments/2026-12-24-older-shape-filter-five/`); each result was
judged by giving old data to the finished code.

- **A record stored whole.** Asked to add tags to an aggregate kept as one JSON value in Redis and to let it be
  renamed, with `persistence` and `hex-store-repository` loaded, the agent read the old records correctly in 2 of 2
  runs, and in 2 of 2 its update rewrote the record from the fields the code declares: a field it did not know was
  gone after a rename that answered 200, and neither reply mentioned it. Nothing is lost in that release; the loss
  comes with the next added field, when a replica of the earlier release updates a record the later one wrote. It is
  earned and written as `persistence` rule 24, for the update alone (*Designing Data-Intensive Applications*, 2nd ed.,
  ch. 5). Reading an older record is not written: no run got it wrong.
- **A queued message.** Asked to add a field to an event whose queue and dead letter hold events without it, the agent
  made the field optional, tested an old event and gave the rollout order in 2 of 2, once with the backlog described
  in the project's README and once without. Not earned; it reopens if a run or a project shows queued messages refused
  after a field was added.
- **A published body**, closed unrun: a field removed or given another type, where D245 found no such break that reached
  a consumer; and a new required request field, judged weak by its verifier, whose prompt would have ordered the
  defect. They reopen on a break that reaches a consumer.

The rule is numbered last so that no citation of the others moves. With it the review of the skills against the
engineering books, backlog 151, is finished.

**Reverse by:** reverting the commits this entry's branch carries, from the parent of its merge.

### D268 — The change reviewer loads no skill
Taken by the maintainer (2026-12-27). Ends one part of D187, that a finding cites the installed skill whose obligation
its scenario breaks, loading that one skill, and D226's condition on such citations.

An agent that may call `Skill` is given the listing of every installed skill, about 24 thousand tokens where the whole
catalogue is installed. The reviewer started at a median of 45 thousand; `spec-reviewer`, without the tool, at 19. In
the 50 review runs of one adopted repository between 2026-12-11 and 2026-12-25, one run loaded a skill, and of 40
findings three named one and none quoted a rule. The lenses are written in the agent's own text, so what it looks for
does not change, but for one thing: it no longer compares a break in a published surface with the declared version,
which moves at the release and not with the change. The pointer to a rule is lost with it.

`Skill` leaves the agent's tools, and with it the sentences that told it to load one and the report's `Cites` line.
`delivery-implementer` keeps the tool: it writes the code the skills govern, and loaded one in all 44 of its runs.

It reopens if a review misses a defect that a skill's rule, loaded, would have shown.

**Reverse by:** reverting the commit that adds this entry.

### D269 — `/kickoff` is removed, and what only it said moves to `CLAUDE.md`
Taken by the maintainer (2026-12-27). The command started a session: it had the agent read `CLAUDE.md`, the rules on
skills, the review questions and the backlog, then report where things stood, and it carried the catalogue's purpose,
the lessons and the way of working.

Most of that is stated where it applies. `CLAUDE.md` loads by itself, `.claude/rules/catalogue.md` when a file under
`plugins/` is opened, and `QUESTIONS.md` is read by a review and holds the lessons. The command and what it read came to
about 56 KB, a second reading of `CLAUDE.md` among them, whatever the task was; and 24 commits touched it in three
months, mostly to follow a change made elsewhere. The maintainer typed it in 18 of the 20 sessions here from 2026-12-12
to 2026-12-16, and in one of the six from 2026-12-17 to 2026-12-26. Whether the sessions without it went worse was not
checked.

Four things it alone told a session are now in `CLAUDE.md`: whom the catalogue is for, that committed work is pushed
without asking while a merge to `main` is the maintainer's, that `.lab/external/` is read before an outside idea is
considered and written to after, and that the last report in `.lab/retro/` is read before a change to how the work goes
is proposed. A shorter command that only read the backlog and the log was not taken: a plain question gets the same.

Earlier entries name `kickoff.md` among the files to restore; that part of them no longer applies.

It reopens if sessions start work without what the command told them, and it shows in the result.

**Reverse by:** reverting the commit that adds this entry.

### D270 — No row of its own for tests in the adopt command's table: backlog 163 closed unbuilt
Taken by the maintainer (2026-12-27). Item 163 proposed a row naming `test-principles` in the table
`/pyhouse-universal:adopt` writes into a project's instructions file, because subagents that fix tests outside
`/pyhouse-delivery:implement` often loaded no Python skill: 8 of 14 in the retro of 2026-12-02 – 12-12. It was to close if
the next count showed the misses again with no defect in the tests they wrote.

The retro of 2026-12-13 – 12-26 counted five such subagents. Four loaded no Python skill; three of the four wrote tests
for a one-off script and for measuring tools, and one worked in a service. No defect was traced to a miss. All 49
runs of `delivery-implementer` that wrote tests loaded `test-principles`, each before its first test. So D158's one row
for Python stays, and the table does not grow with the catalogue.

Against it: one case in a service is little evidence, and nobody read those tests looking for a defect, so "none
traced" is weaker than "none there".

**Reverse by:** taking item 163 from `.claude/backlog.md` as of the parent of this entry's commit, once a defect is
traced to a test written by a subagent that loaded no Python skill.

### D271 — A read that binds a list stays within the store's statement limit
Taken by the maintainer (2026-12-27). Widens `persistence` rule 21 and `test-principles`, *Datastore contract* rule 7,
which asked that a statement stay within the store's limit only where a write takes a batch.

In the retro of 2026-12-13 – 12-26 three repositories, on two kinds of store, had a read that bound a list without
regard to the limit. One failed in production. One was found on a full export: its list was capped at a page, but the
values were long and the limit was on the statement's bytes. The third was caught by a change review: the write beside
it was chunked to respect the limit, and the read of the same ids was not.

- **Only the obligation is general.** The remedy is the store's: chunks in one, an array value or a temporary table in
  another. The rule names the choice and binds none.
- **A list plainly small is bound as it is.** Without that sentence the rule would ask for chunks around a closed set
  or a page of short keys. It holds only where the length and the values are both bounded, which the second of the
  three was not.
- **A list of what to leave out is never split.** Each part of a split "delete what is not named" deletes the rows the
  other parts name.
- **The test crosses the real limit**, where the batch write's crosses a small chunk edge. The mistake seen in a read is
  a limit nobody thought of, or one counted in the wrong measure, and a small chunk size shows neither. The values
  need no rows, so the size costs little.

It reopens if agents chunk lists that are plainly small.

**Reverse by:** reverting the commit that adds this entry.

### D272 — Seeded rows are there for every test of a flat suite or for none
Taken by the maintainer (2026-12-27). Corrects `flat-test-integration-setup` rule 6, which wipes the schema after each
test and said that the next test therefore starts empty.

Where a migration seeds rows that is false for the first test of each process: it finds them, and no later test does. In
one service, whose fixture is older than the catalogue and has the same gap, this cause took three separate fixes
in the retro of 2026-12-13 – 12-26, two of them to neighbouring tests in one file.

- **Two ways, both of them alike for every test**, chosen for each seeded table. One that only the migrations write and
  that references no wiped table is spared from the wipe, which cascades; for any other, the wipe also runs once
  after migrating.
- **`test-principles` reliability rule 2 allows the first way.** It asked for an empty store at the start of every test
  and outranks the family skill, so read literally it forbade sparing a table, which the template's text already
  allowed. It now excepts rows the schema path seeds alike for every test.
- **Telling the test to arrange its rows is not enough**, though the backlog item proposed it as the smallest change:
  the first test still finds the seeds, so its own rows may collide with them and its counts are off.
- **The wipe after migrating takes nothing from a project**, which the item feared: the wipe after each test already
  removes the seeds, so only the first test could have relied on them.
- **The template does not change.** Most services seed nothing, so the rule states the condition and the text beside the
  template says where each addition goes. The hexagonal setup isolates by rollback and is not touched.

**Reverse by:** reverting the commit that adds this entry.

### D273 — No rule that a flaky test is first read as the program's defect: backlog 166 closed unbuilt
Taken by the maintainer (2026-12-27). Item 166 proposed that a test failing now and then be read as a possible defect of
the program before it is made more tolerant. It was to close if the tests made more tolerant had hidden no defect.

Forty cases from the history of nine repositories, 2026-11-15 – 12-27, were read by three agents and their verdicts attacked by a
fourth. No tolerant fix hid a defect nobody knew of. In 30 the test or its environment was at fault; four flaky tests
showed a defect of the program, and it was fixed; two tolerated a weakness written down at the time; three were never
explained; one was no case. Whether `test-principles` was loaded did not separate the good fixes from the bad: one
that failed again was made with it, and two of the four defects were found without it.

Against it: thirteen of the forty came from one session told to reproduce each failure first, so they say little of an
agent not told; and a tolerance added silently inside a large change could have been missed.

It reopens if a test made more tolerant is found to have hidden a defect.

**Reverse by:** taking item 166 from `.claude/backlog.md` as of the parent of this entry's commit.

### D274 — A passing rerun does not clear a failed check
Taken by the maintainer (2026-12-27). Widens `git-branching` rule 1, which said that nothing skips the checks before
landing and was silent on a check that fails once and then passes.

The study behind D273 found what did hide defects. Three of the four that flaky tests showed had first been rerun or
put down to timing by the agent landing a change. One of those changes was merged with the agent writing that it had
not found why the first run hung; the defect was tagged within the hour. Another stood for five days after the rerun.

- **The cause, not a count of green runs.** All three passed on the rerun, one after eight passes on the agent's own
  machine as well.
- **"The change does not touch that code" is no answer.** It was the reason given twice. The defect was on the
  mainline already.
- **A rerun is not forbidden, and an outage does not hold a change.** Where the output shows a runner or a registry at
  fault, the cause is known.
- **A person may still land it**, told that it is unexplained: a rare failure can cost more to explain than to accept,
  and that is not the agent's to weigh.
- **It is a rule on landing, so it sits here and not in `test-principles`.** `delivery-implementer` already refuses to
  retry a failed gate as flaky, but binds only itself.
- **Timing or load is not a cause until something shows it.** Timing was the reason given in two of the three; in the
  third the runner's memory or CPU was blamed when the test hung again, after the release. A test that timed out says
  only that it ran out of time, so the rule names this beside the other two assumptions.
- **None of the three sessions had loaded `git-branching`**, so the rule's text alone would not have reached them. The
  template block carries it too, since that block is what a project copies into its own instructions.

It reopens if agents stop for failures whose output already names an outage.

**Reverse by:** reverting the commit that adds this entry.

### D275 — No catalogue for frontend work, and the marketplace is not split: backlog 157 closed unbuilt
Taken by the maintainer (2026-12-27). Item 157 proposed skills for frontend code like the Python ones, and with
them the split D230 had closed. It was to close if the language-free plugins and a project's own instructions
already caught the frontend defects on record. Five agents read the code, history and sessions of the team's one
TypeScript frontend, outside skills and measurements, and this repository; a sixth attacked their findings.

**The item's own condition was not met, and it closes for other reasons.** Three structural defects are caught by
nothing until they break behaviour: a mechanism copied where it should have been shared, state with more than one
owner, and folders that import each other in a circle. `change-reviewer` does not look for them, by its brief.
Against building:

- **They have cost little so far.** About 8 of 73 fixes had a structural cause, some 0.4% of the lines changed. The
  strongest case is state without one owner: five defects in six weeks, all found without a catalogue.
- **The rules they need are not about frontends**: share at the second use, one owner for a piece of state, imports
  one way.
- **Nothing shows that a skill would hold them.** In all four copies checked the agent had opened the original
  minutes before, so not knowing of it was not the cause. No measurement of a skill on frontend structure was
  found, and a frontend skill enabled in that project was loaded by one agent in 139.

The three rules go into that project's `CLAUDE.md`. Whether they hold is not known.

**The split stays closed** (D230): it would buy a name that does not say Python, for eight paired rules held across
repositories and settings changed by hand in every project that installs the plugins. That also answers what D255
left waiting: a rule on comments in files no Python skill reaches stays with the project.

Against it: that frontend rests on a detailed `CLAUDE.md`, which a new one starts without. A second, small one in
plain JavaScript had none, and one of its files, grown from a prototype, passed 1,700 lines. The sessions of one of
the main authors could not be read.

It reopens if copies keep appearing in that project under the three rules, or a frontend started afresh drifts the
same way.

**Reverse by:** taking item 157 from `.claude/backlog.md` as of the parent of this entry's commit.

### D276 — The base of a meta-repository ships as a plugin of its own, `pyhouse-meta`
Taken by the maintainer (2026-12-27), closing backlog 162. The team starts every task in one repository that holds what
concerns the system as a whole, and a new project should be able to start the same way. D258 had this wait for a second
such repository. There is none, so the risk of copying one application was answered by sorting its content and by two
checks before landing.

- **A plugin in this marketplace, outside the Python graph, and not a dependency of `pyhouse`**, since most projects have
  no use for it. A template repository only starts a new project and carries no later fix to it. A marketplace of its own
  was refused with the split (D275), and would make its dependencies cross marketplaces.
- **One base for both layouts.** A part lives in a folder of this repository or in a repository of its own, so one manifest
  describes a monorepo, a repository over many, and a mix. The setup command says when each fits and leaves the choice
  to the person.
- **One script with no dependency beyond Python.** It is copied, since CI and people without the plugin run it. A TOML
  manifest and a script of its own, where the team has YAML and a Makefile, spare a project a package and a clash with
  its own Makefile. The cost: the team's repository and the base are now two tools, and a fix to one does not reach the
  other.
- **The project owns the texts, the plugin the script.** Running the command again replaces the script on a yes and only
  lists what the texts now lack.
- **Rules for agents stay in the base.** Whoever installs a Claude Code plugin works with agents, so one stage to a
  session, what an agent's prompt says and how to get current are general here. A worktree for every change is asked
  for only where several work on one machine.
- **The order in which an epic goes from brief to specs is not in it** (D264).

**The checks.** Over the team's own files, with their fields renamed, 8 epics lacked a State heading, two accepted records
still held open points and one task had no header; the rest passed. Two agents told to look at no other repository laid
the base for an ML system in four repositories and for a web application in a monorepo. They found the script's worst
defects, a removal that deleted ignored files in silence among them, and that a team with a tracker needs less of it.

**What stands against it.** Both systems were stubs, and no real project has started from it. The script reads English
headings and field names only.

It is worth a second look when a real project has worked from it for a month: what it deleted, and what it added.

**Reverse by:** reverting the commit that adds this entry, which removes the plugin; a repository it was laid into keeps
its files.

### D277 — Rules that held only for the project they came from, found by an audit of the whole catalogue
Taken by the maintainer (2026-12-28), who asked whether two months of fixes, each made for a defect in generated code and
few of them read, had left skills describing particular systems. Ten reviewers read every file under `plugins/` beside the
team's own repositories; four others tried to refute each finding. Of 77, 53 were confirmed, 17 in part, 7 refuted.
**No name of a real system was found.** What had leaked was shape: one system's layout, one team's process, one engine's
model, an older sample's code. The 24 serious ones are corrected here; the small ones wait in the backlog.

Why they got in, so that the next ones do not:

- An edit to a skill answered only "was such a mistake seen" (rule 17 of `meta-skill-author`), which a defect in any one
  system satisfies. It now answers the portability gate too, and what fails the gate goes to that project's own
  instructions.
- The gate did not ask under what circumstances a rule was learnt: a version below 1.0.0, a single release line, who may
  push. Question 4 now does.
- Nothing said that the gate binds commands, agents, hooks and the files `pyhouse-meta` lays. `.claude/rules/catalogue.md`
  does now. Seven of the eight serious findings of the period were in such files or in the delivery skills.

What changed in what the catalogue asks:

- `pyhouse-meta`: a task's kind and fields may be the project's own; a consumer may be built from an agreed contract and
  only lands against a release, a new message's readers first; a part's decisions go where that part keeps them; a
  dotenv file git already tracks is asked about before `.gitignore` hides its kind. The secrets hook still refuses to
  read one (D208, D221): exempting tracked files would also show a secret committed by mistake.
- `pyhouse-delivery`, `test-principles`: a reverse run is listed only where migrations have a reverse; a change to a chart or
  an alert rule is checked by that file's own check. A service's suite still does not test them (D260).
- `pyhouse-git`, `python-versioning`: a release may be cut from a maintenance branch; a member's break is a break of the
  aggregate where the aggregate's own users can meet it; a landed release commit is not amended.
- `python-workspace`: a member may hold statements of its own, and defines no table of the shared store; no deployment
  compose file; the root's `tests/` only with a repository-wide rule.
- `flat-entrypoint`, `flat-test-entrypoint`: a durable obligation binds only where the engine has what it names, since
  an engine may replay nothing, have no progress call or have no schedule of its own. Checked on 2026-12-28 against the
  vendors' documents: DBOS, Restate, Step Functions, Azure Durable Functions, Prefect, Airflow, Dagster. The check
  corrected three claims: Restate runs as a server of its own, Step Functions replays nothing, and Prefect prescribes no
  layout, so `architecture-choice` no longer lists it. A continuation was found only in Azure Durable Functions, a progress
  call only in Step Functions, and loading the orchestration in isolation in none of them.
- `flat-layered`: an output directory is no external system. `persistence`: no normalization of a key in the row mapping;
  only a program with an embedded store of its own migrates it at start. `test-principles`: fixtures a library publishes
  for other repositories ship in its `src/`.
- `hex-conventions`: a repository's class and file are named for its port; an artifact with no row follows the closest one.
  `hex-store-repository`: an entity may be rebuilt from the key its record sits under.

It is worth another audit if the next retro finds a rule of a later date that only one project could follow.

**Reverse by:** reverting the commits of the branch that added this entry, each a subject of its own.

### D278 — A route names the roles it allows; no order among them is assumed
Taken by the maintainer (2026-12-28), from the same audit. `hex-restapi-auth` gated a route by a minimum rank on an ordered
enum, a form both source applications of D39 happened to have. An app whose roles have no order, or that carries scopes,
had no legal gate, and an agent would invent an order that gives one role another's rights. `require_role` now takes the
roles a route allows. It covers ordered roles too, each named, and is shorter by the ranking method and its test.

Against it: with many ordered roles, adding one means visiting every route that should allow it. A forgotten one refuses,
which is the safe side. An app already written with the ladder keeps working and differs from the template.

**Reverse by:** reverting the commit scoped `hex-restapi-auth` on that branch.

### D279 — The audit's small findings are corrected, and a firewall that searches nothing fails
Agreed by the maintainer (2026-12-28). D277 left the small findings of the audit and five leads nobody had checked. The
leads were checked first, two of them by running the code:

- **An architecture test stayed green over a renamed layer.** `test-architecture-rule`'s helper returned nothing for a glob
  that matched nothing and ignored `grep`'s exit code, so a renamed package, a mistyped path and a broken pattern all
  passed. The helper now fails on each, and a new rule is seen failing once. One of several member directories mistyped
  still passes, since a declared directory may rightly be absent.
- **A middleware configured from settings had no legal form.** Middleware is added while the app is built, and building the
  app might read no settings (D140). `create_app` now takes that one settings class as an optional parameter. D140 holds
  for everything else: a test passes the class built with explicit values.
- `hex-test-repository-contract` assigned an entity's field from outside; it uses `replace` as its neighbours do.
- `at-least-once-delivery` rule 3 and `persistence` rule 17 agree; rule 3 now says that finding a value first saves computing
  it and does not deduplicate.
- **Alembic compares check constraints by name since 1.19.2, when asked.** The texts now say "by default". The test at head
  (D236) stays, since it alone sees a changed expression.

Of the small findings, those that change what is asked: a JSON form field is declared as its wire model instead of parsed
in the route; offline migrations are refused unless someone applies the SQL; a revision's own test may go once shipped,
where D236 said it goes; a fix names the check that would have caught it only where no test can (D186); a spec's settings
and metrics are contracts. The secrets hook follows the common forms of the Node and Ruby runners, and an interpreter's
`--env-file`; it stays a best-effort guard (D208). The rest is text deleted or shortened.

**Reverse by:** reverting the commits of the branch that added this entry, each a subject of its own.

### D280 — Alembic's comparison of check constraints stays off in the setup files: backlog 172 closed unbuilt
Closed by the maintainer (2026-12-28). Item 172 proposed that the setup files switch on `alembic.ext.checkconstraint_byname`,
with which `alembic check` reports a check constraint added or removed.

It compares names only, so a changed expression passes, and the test at head (D236) that sees one is needed either way.
Switching it on would add a floor on Alembic's version and invite a reader to take it for that test's replacement.

Against it: where nobody wrote the test at head, a forgotten constraint goes unseen.

It reopens if Alembic compares the expression too, or if a forgotten constraint reaches a deployed schema.

**Reverse by:** taking item 172 from `.claude/backlog.md` as of the parent of this entry's commit.

### D281 — No described agent for checking claims someone else made: backlog 173 closed unbuilt
Closed by the maintainer (2026-12-29). Item 173 proposed one described agent to confirm or refute a list of claims, such
as an audit's findings or a document's statements about the code, in place of a bare agent told its role each time.

Fifty-nine such checks from the five weeks before were read, prompts and reports, by one agent; its counts are
approximate. The checks pay: on a service's documentation the first one faulted 13 to 35 statements of 60 to 118. But bare
agents did that. No failure was clearly caused by something a prompt left out about the role, and the two small breaches
found happened with the rule stated. The role's text was about a fifth of a prompt, the rest being the claims, the sources
and what counts as refuted. More than half of the checks fell in two sessions, and one written procedure was the only
standing caller, with the role already in it; an agent nothing calls is not run (D200).

The defect that did repeat was another: wording a checker proposed in place of a false statement was applied unchecked,
and the recheck then faulted some of it. That procedure's prompts, which are not part of the catalogue, now ask the checker
to verify its own wording as it does a claim.

Against it: no run compared a described agent with a bare one, so that it would find no more is not shown.

It reopens if a check fails because its role was not described, or if a second standing procedure needs the same role.

**Reverse by:** taking item 173 from `.claude/backlog.md` as of the parent of this entry's commit.
