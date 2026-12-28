# Backlog — catalogue edits not yet made

Each entry is **Proposed** (awaiting the maintainer's decision) or **Agreed** (decided, not yet done).
Remove an entry in the change that does it; record the decision in `DECISIONS.md` as usual.

## Proposed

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

### 171. The small findings of the generality audit
**Proposed** (2026-12-28). D277 corrected the 24 serious findings of the audit. These are the rest it confirmed: nobody
gets wrong code from them, but each is a trace of one project or a claim too wide. Each line was checked against
`DECISIONS.md`; what stands after the arrow is the correction the check settled on.

- **`hex-conventions`**: the `<subdomain>:<Name>` notation → an ordinary import sentence, rule 8 deleted. The factory "not a
  stub" and rule 7 → "Name a connection factory for its datastore, per block B", dropping "never a stub" where
  `hex-persistence` `REPOSITORY.md` and `hex-store-repository` cite it. Block C's merging words and rule 9 → "Write what block C
  lists once per app; surface incompatible shapes", keeping "settings class". "At most one relational kind", three
  places → deleted.
- **Hex, others**: `hex-domain-ports` cross-cutting packages → "such as a token verifier, go in their own subdomain package
  (`domain/auth/`)". `hex-application` → drop "detect". `hex-capability-adapter` → the narrowing sentence to one line on `cast`.
  `hex-store-repository` rule 3's compound return, rule 4's "different flavor" clause and the search index's typical
  methods, with the last sentence of `hex-test-repository-contract` rule 16. `hex-wiring` and `hex-restapi-endpoint` → the
  attribute name is a convention, not the library's rule. `hex-persistence` `REPOSITORY.md` → the asyncpg path "is asyncpg's
  under SQLAlchemy; another driver changes it". `hex-project-setup` → the DI library "unless the root is composed by hand".
- **Hex tests**: `hex-test-integration-setup`, moving the migration run holds only for a shared store.
  `hex-test-repository-contract`, the last bullet on a tuple of client and name → deleted. `hex-test-capability-adapter` →
  `Session` to `Redis`, and "container" for a bucket reworded. `hex-test-domain` → the two sentences left from the sample.
- **REST**: `hex-test-app-invariants` → drop "never the source app's dev origin". `hex-restapi-endpoint` rule 21 → `Annotated[Json[Model],
  Form()]`, with rule 14 and the line of `hex-test-restapi-endpoint` that cites it. `hex-restapi-schema` rule 13 → deleted.
  `hex-restapi-app` → "the same shape the central translator emits".
- **`persistence`**: rule 20 → "that test may go"; rule 1 → "a callable that owns its connection never holds it in instance
  state between calls".
- **Python**: `python-workspace` → the sentence on infrastructure with its own schema owner, and rule 8's last sentence, deleted.
  `python-style` → the italic sentence "held so far" deleted. `python-style` and `git-commit-message`, on specs and plans → "such
  documents change as the work moves and may be gone once it is over".
- **Flat**: `flat-entrypoint` → durable obligation 9 deleted, the stream's staleness worded for a queue and a quiet feed too.
  `flat-persistence` → the runner sentence deleted; `SETUP.md`, the test at head "where the schema has either". Both setup
  skills, offline migrations → refused "unless someone applies the SQL it prints".
- **Tests**: `flat-test-integration-setup` → end at "one round trip however many the schema holds". `test-principles`, the padded batch →
  shorter, keeping "the other values match nothing, so the test costs no rows". `test-architecture-rule` → `_UNIT_TESTS`
  deleted.
- **Git and `meta-skill-author`**: the counts from one repository's listings → deleted. `git-commit-message` → "Where no test can
  reach the defect a fix corrects, its body names the check that would have caught it". `git-branching`, the lines written
  into `CLAUDE.md` on checks → "only where the repository has any".
- **`pyhouse-meta`, `pyhouse-delivery`, `pyhouse-secrets`**: `worktree-remove` prints dotenv files first, under a line of their own.
  `agents.md` and `CLAUDE.template.md` → an environment the agent did not start itself. `delivery-spec`, *Settings and
  metrics* → into *Contracts*, "with its meaning and whether it is required". «…» quotes → plain ones, with the script's
  message and its test. `parts.toml` → `<owner or group>`. The hook's list of runners knows Python's only.

**Left to check**, seen on the way and not verified: `hex-restapi-app` rule 7 against `hex-test-app-invariants` rule 10 on
settings; `hex-test-repository-contract` changing an entity from outside; `at-least-once-delivery` rule 3 against
`persistence` rule 17; `test-architecture-rule`'s `_grep` passing when a glob matches nothing; Alembic's opt-in
comparison of check constraints by name, which the setup files do not mention.

## Agreed

Every earlier item has landed or was closed (D130–D178, D191, D192, D195–D198, D201–D210, D212–D214,
D216, D217, D219, D220, D222–D230, D232, D235–D241, D244, D245,
D247, D248, D249, D250, D251, D252, D253, D254, D255, D256, D259, D260, D262, D263,
D264, D265, D266, D267, D270, D271, D272, D273, D275, D276, D277, D278).
