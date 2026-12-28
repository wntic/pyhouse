# Changelog

## 0.54.0 — 2026-12-28

Plugin versions in this release: `pyhouse-meta` 0.1.0 (new), `pyhouse-hex` 0.21.0 (from 0.20.1), `pyhouse-universal`
0.36.0 (from 0.35.1), `pyhouse-flat` 0.18.0 (from 0.17.0), `pyhouse-git` 0.15.0 (from 0.14.0), `pyhouse-delivery`
0.15.2 (from 0.15.1), `pyhouse-secrets` 0.2.1 (from 0.2.0) and `pyhouse` 0.5.1 (from 0.5.0). `pyhouse` only rewords its
description.

This release removes or narrows rules that held only for some projects, and adds a plugin for a system of several parts.
One change is breaking: how a hexagonal service gates a route on a role.

### Breaking

- **A route names every role it allows** (`hex-restapi-auth`, rules 4–7 and 10). `require_role` takes one or more roles
  and lets in exactly those. It used to take one minimum role and let in every role ranked at or above it. An app
  already written from the old templates keeps working as it is. Migrate it before adding routes with the new skill:
  the old gate reads `require_role(Role.X)` as "X or higher" and fails on two roles. In one change:
  1. At each route, name the role it has now and every role ranked above it. With `LOWER` below `HIGHER`,
     `require_role(Role.LOWER)` becomes `require_role(Role.LOWER, Role.HIGHER)`, and `require_role(Role.HIGHER)` stays.
     A role you forget is refused with a 403.
  2. In `restapi/dependencies.py`, declare `require_role(*allowed: Role)`, have it return
     `_RoleDependency(frozenset(allowed))`, and refuse when `user.role not in self.allowed_roles`.
  3. In `domain/auth/role.py`, delete `_RANK` and `satisfies`, and delete the unit test of `satisfies`. Keep the names
     and values of your roles, so that tokens do not change.
  4. Update any client or test that reads the refusal's text. The error class, code and status are the same. The message
     is now "Role not allowed" (was "Insufficient role"), and the context is `{"allowed": [...], "actual": ...}` (was
     `{"required": ..., "actual": ...}`).
  5. Test each gated route under a role it allows and under one it does not (`hex-test-restapi-auth`, rule 17).

### Added

- **`pyhouse-meta`, the repository every task on a system of several parts starts from.** It is the root of a monorepo,
  or a repository of its own over the repositories of the parts, in any language. `/pyhouse-meta:setup` lays it into a
  new or an existing repository: a manifest of the parts, the folders for the system's map, contracts, decision records,
  environments, epics and tasks, how each is written and closed, and `scripts/workspace.py`, which clones the parts, makes
  and removes worktrees, builds the indexes and checks the forms. The texts are yours to edit once laid. Run again, the
  command shows where your files differ and replaces the script only on a yes.

  `pyhouse` does not install it, since most projects have no use for it: run `claude plugin install pyhouse-meta@pyhouse`.
  It brings `pyhouse-git` and `pyhouse-delivery`. The script needs git and Python 3.11 or later.
- **A read over a long list stays within the store's limit** (`persistence`, rule 21). Any statement that binds a list
  is held to the store's per-statement limit, counted as the store counts it, in values or in bytes. A list that can
  reach it is split, or passed in a form the limit does not count, such as one array. A list of what to leave out is
  never split. `test-principles` asks for one test past the real limit.
- **A failed check that passes on a rerun still holds the change** (`git-branching`, rule 1). It lands once the
  failure's output or a reproduction shows the cause, or once a person who was told it is unexplained says to land it.
  To have the rule in your own `CLAUDE.md`, run `/pyhouse-git:adopt` again; its table now also loads `git-branching`
  before a change is landed.
- **A middleware can take its values from settings** (`hex-restapi-app`, rule 7), such as CORS origins. The composition
  root hands them over where it can. Otherwise `create_app` takes the middleware's settings class as an optional
  parameter and builds it only when none is passed. A missing variable stops the process while the app is built, and
  tests pass the class with explicit values.

### Changed

- **A repository's class and file are named for its port** (`hex-conventions`, rule 5), whatever its store:
  `IFooSearchIndex` gives `FooSearchIndex` in `foo_search_index.py`. The class used to be named for the aggregate, so an
  index beside a relational store was also called `FooRepository`. `IFooRepository` still gives `FooRepository`.
- **A JSON document sent in a form field is declared as its wire model** (`hex-restapi-endpoint`, rule 21):
  `Annotated[Json[FooCreateRequest], Form()]`. The route used to parse it by hand.
- **An SDK's untyped value is narrowed by a guard or a parse** (`hex-capability-adapter`), no longer by a bare `cast`.
- **A service run by Prefect is no longer outside the catalogue** (`architecture-choice`, `flat-entrypoint`). A tool that
  only decorates a function is a trigger, and the service keeps its own layout. Airflow and Dagster projects stay
  outside.
- **Durable-execution obligations bind only where the engine has what they name** (`flat-entrypoint`). The ban on
  retries in a healthcheck is gone, so obligations 10 and 11 are now 9 and 10.
- **A stream that can go quiet is alive while its connection is** (`flat-entrypoint`, rule 7), whatever the age of its
  last observation.
- **A workspace member may write its own statements over a shared store** (`python-workspace`, rule 3). It still defines
  no table there.
- **A program migrates its store at start only where the store is embedded and no deploy step does it** (`persistence`).
  Any single process used to be told to.
- **A spec lists a changed setting or metric under Contracts** (`delivery-spec`, rule 4). The separate "Settings and
  metrics" section is gone.
- **An aggregate version moves by the strongest change that reaches its users** (`/release`, `python-versioning`
  rule 13). From 1.0.0 on, a member's break is a major for a bundle; it used to be a minor. Where one artifact hides its
  members, as an image does, `/release` asks whether users can see the change.
- **Several rules ask for less.** A natural key need not be normalized in the row mapping (`persistence`, rule 8). A
  revision's own test may go once it has shipped, rather than must (rule 20). Offline migrations are allowed where
  someone applies the SQL they print (`hex-project-setup`, rule 6; `flat-project-setup`, rule 7). A fix's commit body
  names the check that would have caught the defect only where no test can reach it (`git-commit-message`, rule 5).

### Fixed

- **An architecture test fails when a rule searched nothing** (`test-architecture-rule`, rules 4 and 5). A renamed
  package, a mistyped path or a broken pattern used to leave it green. Your existing test file does not change by itself:
  replace its `_grep` helper with the template's and, in a repository of several members, add
  `test_member_sources_are_found`. There, one mistyped directory among several still passes.
- **`pyhouse-secrets` looks behind the Node and Ruby runners.** It judges the command started through `npx`, `pnpm`,
  `yarn`, `npm exec` or `bundle exec`, and one after a runner's own options, as in `uv --directory svc run`. It refuses
  inline `node`, `bun` or `deno` code that prints an environment loaded with `--env-file`. A `dotenv` command given only a
  template, such as `dotenv -f .env.example list`, is let through. It stays a best-effort guard: `npx -c`, `uvx` and a
  script that prints the environment itself are not followed.
- **Every test of a flat service starts from the same seeded rows** (`flat-test-integration-setup`, rule 6). Where a
  migration seeds rows, only the first test of a run found them. Each seeded table is now spared from the wipe, or also
  wiped once before the first test.
- **`/release` runs from a maintenance branch**, for a fix to a version other than the latest; it used to refuse. It also
  has a release note's open questions answered before the release commit, and no longer amends a release commit that is
  already shared.
- **Folding fixups starts from the remote the request lands in** (`git-branching`, rule 4). In a clone whose `origin` is
  a fork with a stale mainline, the old command could rewrite other people's commits.
- **A change to a chart, a pipeline file or an alert rule lists that file's own check in its spec** (`delivery-spec`,
  rule 5), where it has one. Running migrations down and up again is asked for only where they have a reverse.

## 0.53.1 — 2026-12-27

Plugin versions in this release: `pyhouse-delivery` 0.15.1 (from 0.15.0) and `pyhouse-universal` 0.35.1 (from 0.35.0);
`pyhouse-hex` 0.20.1, `pyhouse-flat` 0.17.0, `pyhouse-git` 0.14.0, `pyhouse-secrets` 0.2.0 and `pyhouse` 0.5.0 are
unchanged. `pyhouse-universal` only rewords what `meta-skill-author` says about the reviewer.

This release makes each review of a change cheaper. Nothing needs changing in a project that uses the catalogue.

### Fixed

- **The change reviewer no longer carries the listing of every installed skill.** `/pyhouse-delivery:change-review`,
  and the review inside `/pyhouse-delivery:implement`, paid about 24 thousand tokens for it on every run where the whole
  catalogue is installed, and almost never loaded a skill. What the reviewer looks for is written in its own text and
  stays, with two differences: a finding no longer has a `Cites` line naming a skill's rule, and the reviewer no longer
  compares a break in a published surface with the version the project declares. The break itself is still reported.

## 0.53.0 — 2026-12-24

Plugin versions in this release: `pyhouse-universal` 0.35.0 (from 0.34.2) and `pyhouse-hex` 0.20.1 (from 0.20.0);
`pyhouse-flat` 0.17.0, `pyhouse-delivery` 0.15.0, `pyhouse-git` 0.14.0, `pyhouse-secrets` 0.2.0 and `pyhouse` 0.5.0
are unchanged.

This release keeps an update from silently erasing data another version of the program wrote. Nothing needs changing
in a project that uses the catalogue. A review will now ask that an update to a record stored whole keep the fields
the code does not know.

### Added

- **An update to a record stored whole keeps the fields it does not know** (`persistence`, rule 24). It binds where
  the store holds a record as one value: a document, a value under a key, a payload column, or a row a merge replaces
  with its newest version. An update that rewrites such a record from only the fields the running version declares
  erases, with no error, a field another version added, during a rolling deploy, after a rollback, or where another
  program shares the store. The update now either has the store change only the named fields, or starts from the stored
  value and replaces what it changed. A retired field is removed by name, in a later release, once nothing running
  reads it. A record rebuilt whole from its source, such as a projection or a cache entry, is exempt, and so is an
  update that names its columns. No existing rule changes its number.

### Changed

- **`hex-store-repository` rule 7 points at the new rule** for what an update keeps of a stored record. Its template,
  which has no update, is unchanged.

## 0.52.0 — 2026-12-23

Plugin versions in this release: `pyhouse-hex` 0.20.0 (from 0.19.2) and `pyhouse-flat` 0.17.0 (from 0.16.1);
`pyhouse-universal` 0.34.2, `pyhouse-delivery` 0.15.0, `pyhouse-git` 0.14.0, `pyhouse-secrets` 0.2.0 and `pyhouse`
0.5.0 are unchanged. `pyhouse-universal`'s skills index only rewords its `hex-restapi-schema` line.

This release bounds what a hexagonal service accepts in a request, makes a flat service's scheduled run over a
period rerunnable, and corrects hexagonal rules and templates that read wrongly. Nothing needs changing in a
project that uses the catalogue. A review will now ask for an upper bound on an unbounded request field, a
period argument on a scheduled run that reads the clock to choose its period, and a data exception translated as
a refused value rather than the store being down.

### Added

- **Every string and list in a request body has an upper bound** (`hex-restapi-schema`, rule 5): a maximum
  length on a string, a maximum number of items on a list, and a maximum length on each string item. Where the
  domain states a limit, the bound restates it; where it states none, the ceiling is the service's own, a named
  module-level constant in the schema module shared by the create and update bodies. A field whose type already
  bounds it, such as an enum, a UUID or a date, needs none. The later rules move up by one.
- **A run over a period takes the period as an argument** (`flat-entrypoint`, rule 17). The process definition
  works the period out, from the time the scheduler gives or else the time the run starts, as the argument's
  default and passes it in; the work never reads the clock to choose it. Rerunning a period or backfilling a
  missed one is the same command with the period given.

### Fixed

- **A hexagonal entity keeps its invariants after every change** (`hex-domain-model` Entity rule 3). A change
  goes through the entity's constructor again or a method of its own that re-runs the constructor's check,
  never through a field assigned from outside, which skips `__post_init__`. `hex-application`'s handler rules
  now defer to it, and the update tests in `hex-test-repository-contract` build the changed entity with
  `dataclasses.replace` rather than assigning its fields. An entity's identity may be the natural key of an
  aggregate with no surrogate, not only a minted UUID.
- **Compensation leaves a cancellation uncaught** (`hex-application`). A cancellation can land after the store
  write has committed, when an undo would delete what the stored record refers to, so like a crash it
  propagates and leaves the external write behind. The template is unchanged.
- **A value the database refuses is a validation error, not the store being down** (`hex-persistence`
  `REPOSITORY.md`). An SQLSTATE in the data-exception class, `22` — a number past its column's range, a string
  past its length, a NUL byte in text — becomes the catalogue's validation class carrying that SQLSTATE,
  matched on the SQLSTATE. It used to answer as the unavailable class: a 5xx logged at error, and a delivered
  unit redelivered until it dead-letters.
- **Several contexts in one hexagonal package are subdomains sharing one model** (`hex-conventions` block C),
  not bounded contexts, and a settings prefix's stem never names a subdomain (`hex-wiring`). An agent asked for
  a second bounded context no longer lets it share the first's model freely.
- **A flat service's framework wrapper may import data-access and client packages** to type the dependencies it
  hands a work unit, never to call them (`flat-layered`). An architecture test written from the old table went
  red on the family's own HTTP template.
- **`hex-domain-model`** no longer cites rules that do not exist for the tunable value object, and says why the
  sort enum's values are lowercase.

## 0.51.1 — 2026-12-22

Plugin versions in this release: `pyhouse-universal` 0.34.2 (from 0.34.1), `pyhouse-hex` 0.19.2 (from 0.19.1) and
`pyhouse-flat` 0.16.1 (from 0.16.0); `pyhouse-delivery` 0.15.0, `pyhouse-git` 0.14.0, `pyhouse-secrets` 0.2.0 and
`pyhouse` 0.5.0 are unchanged.

This release corrects templates and rules that read wrongly. Nothing needs changing in a project that uses the
catalogue. Code written from the old templates logs an unexpected failure without its traceback; a review can add it.

### Fixed

- **A failure a template stops and logs at error now carries its exception.** The hexagonal REST app's error
  handler and the flat HTTP wrapper attach it to a 5xx's log event, and `python-cli` attaches it to a failure on
  the root's exit code. An expected failure still logs at warning without a traceback. In `python-cli` an error
  class gets an exit code of its own only for an outcome the caller handles. A failure whose cause someone must
  read stays on the root's code.
- **A traceback in a log line leaves out the frames' local values** (`python-logging`). They hold whatever the
  frame held, a request body or a token included.
- **No fallback catches, and no adapter raises, a bare `Exception`** (`exception-catalog` rule 10,
  `hex-capability-adapter` rule 8). The fallback catches the library's own exceptions and the errors of reading
  its answer. A defect in the project's own code no longer comes out as the library failing.
- **A value a message handler computes is written once** (`at-least-once-delivery` rule 3). An answer a model gave
  is stored under the message's key, and a redelivery keeps it rather than computing it again.
- **`python-versioning`**: a release note covers whatever a user can observe, an order or an output format, not
  only the declared surface (rule 15). A member that takes a shared library through a workspace edge builds
  against the library as it stands and chooses no release of it (rule 13).
- **`coupling` rule 7** bars writing a rule twice only where its source can change, so it no longer contradicts
  the skill's own licence for a stable duplicate.
- **`architecture-choice`** no longer says a flat service can wait cheaply to become hexagonal. Every rule written
  flat is carried across by the move, so the move is made when its signal appears.

## 0.51.0 — 2026-12-15

Plugin versions in this release: `pyhouse-delivery` 0.15.0 (from 0.14.0), `pyhouse-universal` 0.34.1 (from 0.34.0)
and `pyhouse-hex` 0.19.1 (from 0.19.0); `pyhouse-flat` 0.16.0, `pyhouse-git` 0.14.0, `pyhouse-secrets` 0.2.0 and
`pyhouse` 0.5.0 are unchanged.

This release makes the skill that owns a test file reach the agent writing it. Nothing needs changing in a project
that uses the catalogue. Check that the project's `.claude/settings.json` sets `skillListingBudgetFraction`, as
`/pyhouse:setup` does: below it, the family test skills are listed without their descriptions, and nothing loads
them.

### Changed

- **The implementer loads the skill that owns a test file before writing or changing it**
  (`/pyhouse-delivery:implement`). It used to load only the general test rules, `test-principles` in a Python
  project, so a hexagonal service's endpoint, auth or repository tests were written without the skill that
  states their rules. It now also loads the skill those rules name for that kind of test file, where they name
  one. That holds in every step that touches a test, a fix's regression test and the round of review fixes
  included.

### Fixed

- **`test-principles` names the owning skill for every kind of test file, by family.** Its list used to name
  three of them, so an agent that stopped there wrote a repository, adapter, client, endpoint, auth or
  entrypoint test with no owner loaded. A flat service's HTTP route now goes to `flat-test-entrypoint`, never to
  the hexagonal endpoint skill. In a project of neither family, such as a library or a CLI tool, no skill owns
  the test file and `test-principles` alone applies.
- **A pure-logic method in the hexagonal domain is tested by the rule it computes** (`hex-test-domain`, rule 13),
  each test named for that rule, as `test-principles` names tests, rather than one test named after the method.
- **`meta-skill-author` no longer says the listing budget does not change which skill loads.** A skill that is
  never invoked keeps no description once the budget runs out, so it is not loaded either, and stays that way.

## 0.50.0 — 2026-12-14

Plugin versions in this release: `pyhouse-universal` 0.34.0 (from 0.33.0), `pyhouse-hex` 0.19.0 (from 0.18.0),
`pyhouse-flat` 0.16.0 (from 0.15.1) and `pyhouse-delivery` 0.14.0 (from 0.13.0); `pyhouse-git` 0.14.0,
`pyhouse-secrets` 0.2.0 and `pyhouse` 0.5.0 are unchanged.

Most of this release makes the test suites agents write smaller and cheaper to run. Nothing needs changing in a
project that uses the catalogue: tests written under the old rules still pass. Some of them are now ones the
skills would not ask for, and a review can delete them.

### Changed

- **The gate a change passes holds only fast, reliable tests** (`test-principles`). A test that runs far past
  its layer's budget is first made cheaper: a smaller input, a fixture it does not use dropped, a process
  shared. If that is not enough, it moves to a scheduled run instead of being deleted. A mark registered once in the
  runner's configuration does the move: the gate's command deselects the mark and the scheduled run selects
  it. Where the project has no scheduled run, the test stays in the gate and the agent asks you for one
  rather than inventing it.
- **A process the suite starts is started once per test process** (`test-principles`, *Fixture scope rules*):
  a server, an orchestration engine's test server. A test starts one of its own only when it checks what the
  process does as it starts, counts what one process holds, or changes its environment. In the hexagonal
  family a live server on a loopback port is earned only by what an in-process transport cannot show, and the
  tests a shared server serves take the store's wipe, since it writes through its own connections
  (`hex-test-restapi-endpoint`).
- **A service no longer tests what its program does not read or another owner holds**: deployment values,
  a pipeline file, alert rules (`test-principles` *What earns a test*, `delivery-spec` rule 5, the
  implementer's step 2). Those are checked where they live. The configuration the program reads is checked by
  the program itself, which refuses to start without it. A data file the repository ships and its code reads
  is still tested, cheaply, by passing each file through the program's own loader. The two examples of a test
  to keep that the previous release gave, settings against the deployment's values and the metric name an
  alert reads, are gone. A spec entry asking for such a test is declined, with the reason given.
- **A fixed defect of resources gets a regression test too** (`test-principles`, `delivery-spec` rule 2):
  memory, time, work that grows with the data. It runs on the smallest input that still shows the defect, on
  data the test builds, never on a deployment's numbers. If even that takes minutes, it runs in the scheduled
  run. "It shows only at production volume" no longer excuses a fix from its test.
- **Every outcome of one action is asserted in the one test that runs it** (`test-principles`, AAA rule 3).
  A second test that repeats the same setup and run to check another outcome is not written. The flat
  entrypoint template now checks the rows, the result and the request in one test instead of two
  (`flat-test-entrypoint`).
- **An enum's values are pinned only where no other test already checks them** (`hex-test-domain`). That
  means where they are stored, sent or received and neither the schema test at head nor a test at the
  service's edge sees a renamed value. The test that an unknown value is refused is gone: it tested the
  standard library. Rules after it are renumbered, 14–19 to 13–18.
- **Smaller trims in the hexagonal and flat test skills.** The application-handler fakes no longer record
  `updated` calls, because reading the value back already catches a handler that never saves. A separate
  `test_app_constructs.py` is no longer written beside the operation walk, which already builds the app. The
  flat service-client template checks its one error branch with one status, not four.
- **An anonymous caller's `401` is proven once for the app, never per route.** The testing pyramid in
  `test-principles` now names `hex-test-restapi-auth` as that check's owner.
- **A spec's key names one spec on the mainline** (`delivery-spec` rule 11). Where two branches take the same
  key, the change that lands later renames its own spec and its references to it. A duplicate already on the
  mainline is no precedent.

## 0.49.0 — 2026-12-13

Plugin versions in this release: `pyhouse-universal` 0.33.0 (from 0.32.1); `pyhouse-hex` 0.18.0,
`pyhouse-flat` 0.15.1, `pyhouse-delivery` 0.13.0, `pyhouse-git` 0.14.0, `pyhouse-secrets` 0.2.0 and `pyhouse`
0.5.0 are unchanged.

### Added

- **A skill's author is asked what shows a new rule is needed** (`meta-skill-author`, rule 17). Before a rule
  goes into a skill, or an existing one is widened, the author names what shows it is needed: a defect in
  what an agent wrote, a run of an agent without the rule getting it wrong, or a decision the project took
  against the common default that an agent cannot find in its files. A rule an agent already follows, or
  one stating what it finds for itself, is left out. It holds for a team's own skills as much as for the
  catalogue's, so an agent writing one with `meta-skill-author` loaded writes fewer rules, and keeps the
  team's own decisions. Rules already in a skill, or moved and reworded, are not asked for evidence.

### Changed

- **`coupling` now gives the answers its source book gives** where it used to differ. Unrelated code kept
  together is moved apart, where the skill used to say merge or split. A queue between two components loosens
  how their failures and releases are bound but leaves what they know of each other as strong as before. A
  commit log is evidence of how often something changes, not the measure: churn from fixes reads high, and a
  core area too tangled to touch reads low. Knowledge flows from the side that is depended on, so a message's
  schema is its producer's. A response type declared for an endpoint is a contract even when its fields
  mirror the model. The skill is reworded throughout, with the same rules and the same triggers, so nothing
  needs changing in a project that uses it.

## 0.48.1 — 2026-12-12

Plugin versions in this release: `pyhouse-universal` 0.32.1 (from 0.32.0) and `pyhouse-flat` 0.15.1 (from
0.15.0); `pyhouse-hex` 0.18.0, `pyhouse-delivery` 0.13.0, `pyhouse-git` 0.14.0, `pyhouse-secrets` 0.2.0 and
`pyhouse` 0.5.0 are unchanged.

### Changed

- **The flat family now says what the literature calls it** (`flat-layered`, `architecture-choice`). It is the
  layered architecture, as Richards and Ford call it, beside package by layer and transaction scripts, which
  were already named. It differs from the hexagonal family in the direction of its dependencies: they run down
  to the data access, where a hexagonal service's run in to its domain. `flat-layered` no longer says that a
  flat service's dependencies "point wherever they need to", which contradicted that. They point at concrete
  implementations. No rule changed, and the family and its skills keep their names, so nothing needs
  updating in a project that uses them.

## 0.48.0 — 2026-12-07

Plugin versions in this release: `pyhouse-git` 0.14.0 (from 0.13.0) and `pyhouse` 0.5.0 (from 0.4.0);
`pyhouse-universal` 0.32.0, `pyhouse-hex` 0.18.0, `pyhouse-flat` 0.15.0, `pyhouse-delivery` 0.13.0 and
`pyhouse-secrets` 0.2.0 are unchanged.

### Changed

- **A shared commit-msg hook is now enabled in your colleagues' clones too, not only in yours**
  (`/pyhouse-git:install-commit-hook shared`, and so `/pyhouse:setup`). `core.hooksPath` is set per
  clone, and the command used to only ask you to add it to a setup script, which a new repository
  usually does not have yet. It now also writes two things to commit with the hook:
  - a `SessionStart` hook in `.claude/settings.json`, which sets `core.hooksPath` in every clone where
    a Claude Code session opens. It does this only where nothing has set the path yet and the clone
    has no hooks of its own. Otherwise it changes nothing and prints one line saying why the hook does
    not run in that clone, so the session can tell the person;
  - the one-line `git config` command where a contributor reads how to start, in `README.md` or
    `CONTRIBUTING.md`. It also goes into a setup target, if the repository already has one.

  If a hook manager such as pre-commit or husky runs the hook, no session hook is written, and the line
  names the manager's own install command. To undo it, delete the hook file, the `SessionStart` entry
  and the line.
- **Running the command again in a repository that already has the hook no longer stops at once.** It
  enables the hook in your clone if it is not enabled, and adds whatever of the above is missing.
  `/pyhouse-git:adopt` now offers it in that case too. To upgrade a repository set up before this
  release, run `/pyhouse-git:install-commit-hook shared` there once and commit what it writes.

## 0.47.0 — 2026-12-04

Plugin versions in this release: `pyhouse-universal` 0.32.0 (from 0.31.0), `pyhouse-hex` 0.18.0 (from
0.17.0) and `pyhouse-flat` 0.15.0 (from 0.14.0); `pyhouse-delivery` 0.13.0, `pyhouse-git` 0.13.0,
`pyhouse-secrets` 0.2.0 and `pyhouse` 0.4.0 are unchanged.

### Changed

- **A stored enum's check constraint is built from the enum, not typed out a second time**
  (`persistence` rule 11). Before, a member added to the enum but not to the constraint passed every test
  and failed its first write in production. Now the table declaration takes the constraint's values from
  the enum, so a new member makes the declared schema differ from the migrated one. The test at head that
  compares the two fails until a revision widens the constraint. The revision still writes the values out,
  in the enum's order, and never imports the enum: one that did would widen a fresh database but never a
  deployed one. In an existing service, replace a hand-typed value list in a table's check constraint with
  one built from the enum; `hex-persistence` shows the expression.
- **Both families say how the test at head compares a check constraint or a partial index's predicate.**
  Postgres stores a constraint in its own rendering, so comparing it with the declared text differs on
  every check. Instead the test creates the declared tables in a scratch schema inside its rolled-back
  transaction and compares the two definitions as Postgres returns them. `flat-test-persistence` now
  points at this test, as `hex-test-repository-contract` already did.

## 0.46.0 — 2026-12-04

Plugin versions in this release: `pyhouse-universal` 0.31.0 (from 0.30.0), `pyhouse-hex` 0.17.0 (from
0.16.1), `pyhouse-flat` 0.14.0 (from 0.13.1) and `pyhouse-delivery` 0.13.0 (from 0.12.0); `pyhouse-git`
0.13.0, `pyhouse-secrets` 0.2.0 and `pyhouse` 0.4.0 are unchanged.

This release is about what a test suite costs and what a test is for. Agents writing tests from the
catalogue now write fewer of them, and a review against it will flag tests that guard nothing. Nothing in
an existing suite has to change to upgrade.

### Added

- **A test is written for a defect its author can name** (`test-principles`, *What earns a test*). A test
  is kept where the mistake it guards would pass silently or do harm in production; one whose mistake the
  type check, the build or another test already catches before the change ships is not written, whatever
  a spec lists. A test that only restates a configuration, a schema or a list of names is replaced by one
  that compares the two sources that must agree, or pins the value where the other source is outside the
  repository — rows already stored, clients already deployed.
- **The app's error handler is tested once, in `tests/integration/api/test_error_handler.py`**
  (`hex-test-restapi-endpoint`). Each status the handler maps — malformed input to 422, not found to
  404, a conflict to 409 where the aggregate has a uniqueness constraint — is proven there, through one
  route that produces it, instead of in every endpoint's file.

### Changed

- **An endpoint's own test file holds its happy path and the refusals the route makes itself** — a bound
  its signature declares, such as a page-size ceiling, or a body part it validates itself. It no longer
  holds one test for every error code the route advertises. In an existing service those tests still
  pass; they simply stop being asked for.
- **A behaviour is asserted at the cheapest layer that can see it** (`test-principles`). A layer above
  asserts only what it adds. A store's shared error translator is proven once for a write and once for a
  read, not once per method, and in `flat-test-persistence` once per store where several classes share
  it.
- **A migration revision gets a test of its own only where it rewrites, deletes or refuses rows**
  (`persistence` rule 20), and that test is deleted once the revision has shipped everywhere; the round
  trip of the whole history proves the rest. `hex-test-repository-contract` no longer names a
  `test_<NNNN>_migration.py` file per revision.
- **What Alembic's comparison skips is checked by a test at head:** a check constraint's expression and a
  partial index's predicate, in both families. The flat family now runs `alembic check` after a change to
  the tables and a revision, as the hex family already did.
- **The reset between integration tests does not grow with the schema** (`test-principles` reliability
  rule 2), and a test that takes no store does not pay for one. In the flat family the conftest may sit in
  the directory of the tests that reach the relational store, and a store emptied one table at a time
  empties only the tables that hold rows. The Postgres wipe is unchanged.
- **Every test runs in a check whose failure someone sees** — the gate a change passes or a scheduled run
  whose failure reaches a person. A test that runs nowhere is deleted or moved into one.
- **`hex-test-domain` pins an enum's values only where they are stored, sent or received.** An enum that
  never crosses the process's edge gets no test of its values, and the exception catalogue no longer gets a
  unit test of its own shape.
- **`/pyhouse-delivery:implement` may stop with more questions.** The implementer returns every entry of a
  spec's behaviour list that earns no test by the rule above as a question with its reason, and you
  decide whether it is dropped. A spec (`delivery-spec` rule 5) no longer lists such entries, nor a
  schema change's reverse where the project runs its migration chain whole.

## 0.45.0 — 2026-11-30

Plugin versions in this release: `pyhouse-delivery` 0.12.0 (from 0.11.0); `pyhouse-universal` 0.30.0,
`pyhouse-hex` 0.16.1, `pyhouse-flat` 0.13.1, `pyhouse-git` 0.13.0, `pyhouse-secrets` 0.2.0 and
`pyhouse` 0.4.0 are unchanged.

### Added

- **A feature's spec is read by an agent that did not write it, before it can be ready.** The new
  `spec-reviewer` agent, which `/pyhouse-delivery:spec` starts, asks two questions: what the spec
  contradicts — itself, a decision record, another spec, the repository's agent instructions — and what
  goes wrong if it is built exactly as written. Each finding is two statements that disagree or a
  scenario that goes wrong, never form or wording. You are shown every finding with its answer — the
  spec corrected, the finding shown to be wrong, or left open for you to accept — and what was corrected
  is read once more. A fix's spec has no such reading. Specs written together are read together, by one
  reviewer, and stay drafts until then. Where no agent can be started, you are told the spec was not
  read before you accept it. The reading costs tokens on every feature.

### Changed

- **A spec's statements about today's system are checked while the draft is written,** rather than after
  you have seen it. What a check refutes is corrected by the author where you have not been shown it.
  What you said, what a decision record says and what you have been shown is still corrected with you.
- **You accept the spec last,** once its statements have passed their check and the findings of its
  reading are answered, as it then stands. An acceptance given before the spec was corrected no longer
  makes it ready.
- **A draft that contradicts a decision record is brought to the record by its author.** It comes to you
  only where the correction changes a record, or a goal, scope or contract you have been shown, or where
  the choice is yours. A ready spec is still corrected only by you.

## 0.44.0 — 2026-11-30

Plugin versions in this release: `pyhouse-delivery` 0.11.0 (from 0.10.1) and `pyhouse-universal` 0.30.0
(from 0.29.1); `pyhouse-hex` 0.16.1, `pyhouse-flat` 0.13.1, `pyhouse-git` 0.13.0, `pyhouse-secrets`
0.2.0 and `pyhouse` 0.4.0 are unchanged.

### Breaking

- **The change review moves to `pyhouse-delivery`, which no longer installs `pyhouse-universal`.**
  `/pyhouse-universal:change-review` is now `/pyhouse-delivery:change-review`, with the same arguments.
  The `change-reviewer` agent moves with it. The old name is not kept as an alias. To upgrade:
  1. Update both plugins together: `claude plugin update pyhouse-delivery@pyhouse` and
     `claude plugin update pyhouse-universal@pyhouse`. With only `pyhouse-universal` updated, an older
     `/pyhouse-delivery:implement` calls a command that is gone.
  2. Replace the old name wherever your repositories write it, such as `CLAUDE.md` or a saved prompt.
  3. If you have `pyhouse-universal` or a family without `pyhouse-delivery`, install the review with
     `claude plugin install pyhouse-delivery@pyhouse`.
  4. If `pyhouse-universal` came only with `pyhouse-delivery` and you want to keep it, run
     `claude plugin install pyhouse-universal@pyhouse`. Until you do, `claude plugin prune` may remove it.

### Changed

- **`pyhouse-delivery` works in a repository of any language, and depends on nothing.** Install it alone
  for a frontend or a service in another language: you get the spec, its implementation and the review,
  and no Python skills. The tests follow the project's own test rules. In a Python project with
  `pyhouse-universal`, they still follow `test-principles`.
- **`delivery-spec` states what a fix's regression test must show.** It is seen to fail on the code being
  fixed, on the defect's own symptom. Where no test inside the suite can reach the defect, the spec and
  the fix's commit message say so and name the check that would have caught it. The rule used to point
  at `test-principles`, which a project without Python does not have.
- **An implementer's tests must assert the result itself, so that a wrong one fails,** for a fix as well
  as a feature, whatever the language.

## 0.43.1 — 2026-11-30

Plugin versions in this release: `pyhouse-delivery` 0.10.1 (from 0.10.0); `pyhouse-universal` 0.29.1,
`pyhouse-hex` 0.16.1, `pyhouse-flat` 0.13.1, `pyhouse-git` 0.13.0, `pyhouse-secrets` 0.2.0 and
`pyhouse` 0.4.0 are unchanged.

### Fixed

- **An implementer's report no longer goes past the agent that ran `/pyhouse-delivery:implement`.**
  Where that agent was itself a subagent, an implementer that ended its turn to wait for a long gate
  made Claude Code end the agent's run, and the report went to your main session, which had to pass it
  back. The implementer now waits for such a command without ending its turn.

## 0.43.0 — 2026-11-30

Plugin versions in this release: `pyhouse-delivery` 0.10.0 (from 0.9.0); `pyhouse-universal` 0.29.1,
`pyhouse-hex` 0.16.1, `pyhouse-flat` 0.13.1, `pyhouse-git` 0.13.0, `pyhouse-secrets` 0.2.0 and
`pyhouse` 0.4.0 are unchanged.

### Added

- **A spec's claims about systems you do not own are checked.** Where the change relies on how another
  system behaves, such as a gateway, a vendor's API or another team's service, `delivery-spec` has the
  claim checked against that system's source, the documentation of the version in use, or a
  measurement. Where no check is possible, or you did not agree to the one that is, the spec marks the
  claim unchecked in the sentence that makes it. Such a spec can still be ready, so look for the mark
  when you accept it.

### Changed

- **You are asked fewer questions while a spec is written.** An agent asks only where neither the code
  nor the records answer, another answer would change what your users get, a contract, money or data,
  or be costly to undo, and more than one answer is reasonable. It decides the rest and lists those
  decisions, each with its reason, as assumptions in the message that shows you the draft: that list is
  where you overturn one. Questions that do not depend on each other now come in one message, each with
  its options and a recommendation, where `/pyhouse-delivery:spec` used to ask one per turn. These are
  rules of `delivery-spec`, so they also hold where an agent writes a spec without the command. A
  consent another rule requires is still asked for.
- **`/pyhouse-delivery:spec` shows a fix's draft by its symptom, cause and regression test.** It named
  only a feature's sections before.

## 0.42.0 — 2026-11-24

Plugin versions in this release: `pyhouse-secrets` 0.2.0 (from 0.1.0); `pyhouse-universal` 0.29.1,
`pyhouse-hex` 0.16.1, `pyhouse-flat` 0.13.1, `pyhouse-git` 0.13.0, `pyhouse-delivery` 0.9.0 and
`pyhouse` 0.4.0 are unchanged.

### Breaking

- **`pyhouse-secrets` now refuses by default.** Its `mode` option defaults to `enforce`: reading or
  destroying a file of secrets is refused instead of only recorded. It also refuses when the option has
  no value at all, so the guard is never off by accident. The rules for what it allows and refuses have
  not changed. If Claude Code stored `log` when you enabled 0.1.0, that value is kept and nothing
  changes until you set the option to `enforce` in `/plugin`. To keep recording only on a new install,
  set it to `log` there. Either way, every decision about a call that names a file of secrets is still
  written to `decisions.jsonl` in the plugin's data directory. If you kept your own hook guarding these
  files while 0.1.0 only recorded, you can remove it once the plugin enforces.

## 0.41.0 — 2026-11-23

Plugin versions in this release: `pyhouse-git` 0.13.0 (from 0.12.0); `pyhouse-universal` 0.29.1,
`pyhouse-hex` 0.16.1, `pyhouse-flat` 0.13.1, `pyhouse-delivery` 0.9.0, `pyhouse-secrets` 0.1.0 and
`pyhouse` 0.4.0 are unchanged.

### Breaking

- **`/release` no longer waits for you to approve the release note.** Once you confirm the version, it
  writes the note with `/release-notes`, commits it with the version fields, tags the commit and shows
  the note in its report. The version is still the one thing it asks about, and it still pushes nothing
  unless you ask. Until you push, a wrong note can be fixed by amending the release commit and tagging
  it again. If you want the note read before every release, say so in your repository's own release
  rules, for example a `## Releasing` section in `CLAUDE.md`. `/release-notes` reads those rules first,
  and `/release` then shows the note and waits.

## 0.40.1 — 2026-11-23

Plugin versions in this release: `pyhouse-universal` 0.29.1 (from 0.29.0) and `pyhouse-hex` 0.16.1
(from 0.16.0); `pyhouse-flat` 0.13.1, `pyhouse-git` 0.12.0, `pyhouse-delivery` 0.9.0, `pyhouse-secrets`
0.1.0 and `pyhouse` 0.4.0 are unchanged.

### Fixed

- **A lock now guards an update only where every writer of the record takes it.** 0.40.0 allowed a
  lock taken by the read as one way to keep a concurrent change, but did not say who has to take it.
  An agent could then lock the read in its new handler and leave an existing handler that reads and
  writes the same record back without the lock. That handler still waits only at its write, then writes
  its stale value over the other change. Now `persistence` and the hexagonal update handler's guidance
  both say that every writer that reads the record before writing it takes the lock first. A writer
  that reads nothing, such as an atomic update, needs none. The version guard is unaffected: the
  repository's one `update` checks and advances it for every handler. If you guarded an update with a
  lock, check that every other handler writing that record from what it read takes the same lock.

## 0.40.0 — 2026-11-22

Plugin versions in this release: `pyhouse-universal` 0.29.0 (from 0.28.0) and `pyhouse-hex` 0.16.0
(from 0.15.1); `pyhouse-flat` 0.13.1, `pyhouse-git` 0.12.0, `pyhouse-delivery` 0.9.0, `pyhouse-secrets`
0.1.0 and `pyhouse` 0.4.0 are unchanged.

### Changed

- **An update that reads a record, changes it and writes it back no longer loses a concurrent change.**
  Before, the hexagonal update handler the catalogue shows read the record in one call and wrote every
  field back in another, with nothing in between. When two requests edited one record at once, the
  second write silently undid the first. That holds even on one replica, since one async process
  serving two requests is two callers. An agent copying the handler copied the defect with it. Now
  `persistence` asks that such a write go through only if what was read still holds. That can be an
  atomic update the store computes itself (the only form for a counter or a running total), a version
  or compare-and-set check, or a lock the read takes in the writing transaction. A write that finds the
  value changed refuses instead of overwriting.
  In a hexagonal service, unless one writer per record is guaranteed (a consumer partitioned by the
  record's key), the aggregate carries a version the repository's `update` checks and advances. A
  mismatch raises your catalogue's conflict class, distinct from not-found, and the PATCH route
  declares 409 for it. The handler itself stays load, change, write. The repository contract suite
  gains a test that writes at a version another write has moved past. The update test compares
  against the entity at its next version. The version the guard checks is the one the handler read:
  asking clients to send one is a choice of your API, not part of this guard. No template changed, so
  code you generated earlier is not rewritten. Review existing update handlers that read and save back
  without a version.

## 0.39.0 — 2026-11-22

Plugin versions in this release: `pyhouse-git` 0.12.0 (from 0.11.0); `pyhouse-universal` 0.28.0,
`pyhouse-hex` 0.15.1, `pyhouse-flat` 0.13.1, `pyhouse-delivery` 0.9.0, `pyhouse-secrets` 0.1.0 and
`pyhouse` 0.4.0 are unchanged.

### Changed

- **`/release` writes the release note before the tag and commits it with the release.** Before, the
  release commit held only the version numbers, and you ran `/release-notes` after the tag, as a commit
  of its own. Now, where your repository keeps its notes in a changelog file it writes by hand,
  `/release` runs `/release-notes` once you confirm the version and shows you the draft. Only after you
  approve it does it commit the note together with the version numbers and put the tag on that commit.
  So you read the note before the tag, which cannot be taken back, and the tagged tree holds the note
  that describes it. Where a release tool such as release-please or towncrier owns the notes, where
  they live only on the forge's release pages, or where you keep none, `/release` works as before.
  `/release-notes` run on its own also works as before.

## 0.38.0 — 2026-11-22

Plugin versions in this release: `pyhouse-universal` 0.28.0 (from 0.27.0) and `pyhouse-delivery` 0.9.0
(from 0.8.0); `pyhouse-hex` 0.15.1, `pyhouse-flat` 0.13.1, `pyhouse-git` 0.11.0, `pyhouse-secrets` 0.1.0
and `pyhouse` 0.4.0 are unchanged.

### Added

- **`/pyhouse-universal:change-review` answers your project's own review checks.** The review asks the
  same questions of every project, so it misses what only your project has learned breaks, such as a
  number one file sets and another relies on, or a value only one path of several honours. Write those
  down in `.claude/review-checks.md`. Give each check a trigger that can be seen in a diff, what to
  check, and the incident it came from. The reviewer reads the file from the change's base, never from
  the change itself, so a change cannot weaken the checks it is judged by. It answers only the checks
  whose trigger the diff matches, after its usual questions. A finding from a check stands on a concrete
  scenario like any other, and the report's new `Checks:` line says which checks matched and what each
  found. Without the file nothing changes. The catalogue ships no checks: add one when you fix a defect
  the review missed but could have seen in the diff that brought it in.

### Changed

- **`/pyhouse-delivery:implement` lets the agent edit a file of secrets without reading it.** Before,
  every edit to a dotenv file became a step for you to run. Now the agent makes the edits that need no
  value it lacks, such as appending a key whose value the spec or the project gives, a check that
  prints no value, or a copy into a new checkout, as long as it never reads the file. It still never
  removes or overwrites a line it did not write. A step stays yours where it needs a secret's value or
  an account the agent does not have, deletes something from an environment that is not the agent's,
  or changes a line already in the file. The reply now lists each file of secrets the change edited.

## 0.37.0 — 2026-11-19

Plugin versions in this release: `pyhouse-secrets` 0.1.0 (new) and `pyhouse` 0.4.0 (from 0.3.0);
`pyhouse-universal` 0.27.0, `pyhouse-hex` 0.15.1, `pyhouse-flat` 0.13.1, `pyhouse-git` 0.11.0 and
`pyhouse-delivery` 0.8.0 are unchanged.

### Added

- **`pyhouse-secrets`, a guard that keeps an agent out of files of secrets.** A new plugin with no
  skills, only a hook that runs before Bash, Read, Grep and Write. It stops an agent from reading a file
  of secrets, so the values never enter the conversation, and from destroying one. That covers `.env`,
  `.env.*`, `*.env` and `.envrc` in any case, but not a template ending `.example`, `.sample`,
  `.template` or `.dist`, nor a file under the system's temporary directory. It judges what a command
  does to the file, not whether the name appears in it.
  - **Allowed:** naming the file in a search pattern, an exclusion, a document or a commit message;
    `test -f`, `ls`, `git check-ignore`; checks that print no value, such as `grep -q '^KEY='`,
    `grep -c`, `cmp -s`, `wc -l` or a hash; appending with `>>`; editing a key in place with `sed -i`;
    loading the file into a process with `set -a; . FILE; set +a` or `--env-file`; copying or moving
    it to a new path that git ignores, for example into a worktree, one file at a time.
  - **Refused:** printing the content; removing the file; writing over it; and a `git clean`,
    `rm -r`, `find -delete`, `rsync --delete` or `git worktree remove` that would take it with it.
    Printing what a load put in the environment is refused too, by `env`, `printenv`, an `echo` of a
    loaded variable or `set -x`.

  Installing `pyhouse` now brings it. To install it on its own, in a repository of any language, run
  `claude plugin install pyhouse-secrets@pyhouse`. It needs `python3` on the machine; without it the
  hook does not run and nothing is guarded.

  **This release only records.** Its `mode` option starts at `log`: nothing is refused, and every
  decision about a call that names a file of secrets is appended to `decisions.jsonl` in the plugin's
  data directory, `~/.claude/plugins/data/<plugin>/`, readable only by you. Read the record before you
  turn on refusals. Once it shows no refusal you would not want, set `mode` to `enforce` in `/plugin`
  (the plugin's settings). If you already keep a hook of your own that blocks reading these files, leave
  it on until then, so the weeks of recording are not weeks without a guard.

## 0.36.0 — 2026-11-18

Plugin versions in this release: `pyhouse-universal` 0.27.0 (from 0.26.0), `pyhouse-hex` 0.15.1 (from
0.15.0), `pyhouse-git` 0.11.0 (from 0.10.1), `pyhouse-delivery` 0.8.0 (from 0.7.0) and `pyhouse` 0.3.0
(from 0.2.0); `pyhouse-flat` 0.13.1 is unchanged.

### Added

- **`/pyhouse:setup` raises the skill-listing budget.** With every plugin installed, the catalogue
  overruns Claude Code's default skill listing, and 32 of its 53 skills were listed by name alone,
  without their description. The command now sets `"skillListingBudgetFraction": 0.03` in the project's
  `.claude/settings.json`, which lists every description with room for other plugins' skills; it costs
  about 3% of a 1M-token context window. A value of 0.03 or more already there is kept, and a lower one
  in `.claude/settings.local.json`, which overrides the project file, is named for you to change. In a
  repository you set up before this release, run `/pyhouse:setup` again, or add the key by hand.

### Changed

- **The linter configuration selects six security rules.** `python-toolchain`'s rule selection now
  refuses `exec` and `eval` (`S102`, `S307`), unpickling (`S301`), `yaml.load` with a loader that can
  construct arbitrary objects (`S506`), and a process started through a shell — `subprocess` with
  `shell=True`, `os.system` or `os.popen` (`S602`, `S605`). The rest of the security family is not
  selected: it fires on a test's `assert`, a fixed argument list and SQL holding a trusted constant. A
  project whose configuration an agent writes or updates from this skill gets the six; existing code
  that makes one of these calls then fails the lint, and since no suppression is sanctioned for them, the
  call is rewritten — a safe loader, an argument list without a shell — rather than silenced.
- **A change to stored rows is a migration revision of its own.** Where two versions of a program run
  against one store at once, `persistence` now has a backfill or a correction of stored rows written as
  its own revision, never inside one that changes the schema, and run once every running version writes
  the new shape — after the expand, at the latest just before the contract that relies on it. Run with
  the expand, it misses the rows the old code writes afterwards and can hold the schema change's lock for
  as long as it runs. A change asked for whole now delivers its first release and names what each later
  one carries, and a revision that changes only rows reverses what it can and is otherwise a no-op on
  downgrade, rather than refusing. `hex-persistence` points at this rule instead of stating the split
  without its reason, and a flat service now meets it through the `persistence` rule it already cites.
- **An agent fixes or reports a hook's refusal and never bypasses it.** `/pyhouse-git:commit` and the
  `/pyhouse-delivery:implement` implementer no longer commit with `--no-verify` or with the hooks path
  pointed elsewhere when a hook refuses: they fix what the hook names and commit again, or report the
  refusal with its output. The `commit-msg` hook still tells you how to bypass it once; that way out is
  yours.

### Fixed

- **`meta-skill-author` no longer says the catalogue fits the listing budget.** It gave the descriptions'
  total as ~38,700 characters, enough to fit; they are ~41,400, past the default. It also stops asking an
  author to weigh each character of a description against another skill's, since which skill loads was
  measured not to depend on the budget.

## 0.35.0 — 2026-11-16

Plugin versions in this release: `pyhouse-delivery` 0.7.0 (from 0.6.0); `pyhouse` 0.2.0,
`pyhouse-universal` 0.26.0, `pyhouse-hex` 0.15.0, `pyhouse-flat` 0.13.1 and `pyhouse-git` 0.10.1 are
unchanged.

### Changed

- **The tests' base no longer stubs out code that still works.** Before writing the tests, the
  implementer lays the names they need. Where the spec changes an existing name's signature, that name
  now keeps today's body whenever the body still runs under the new signature, and only where it cannot,
  for example because a parameter it reads is gone, is the whole body replaced by the not-implemented
  error. It never writes a body that serves both the old and the new signature. A caller whose existing
  call the new signature breaks follows the same rule: its call is updated where its body still runs,
  and it is stubbed only where it cannot run. Fewer commits between the tests and the code leave a path
  that used to work broken.
- **The red tests' base is stated, and what to do about it.** The tests' base fails your gate by design,
  because every test in it has to fail before the code exists. When a branch lands with a merge commit
  that keeps every commit, that failing commit sits beside your mainline's first-parent history, which is
  where the guarantee holds that every merge passes. Read that history with `git log --first-parent`,
  and bisect it with `git bisect start --first-parent`. Where your repository promises that every
  commit passes, not only every merge, fold the tests' base into the code after the review and before
  the branch lands; `delivery-change-contract` allows this once the change has been measured from it.
- **`/pyhouse-delivery:implement` accepts a reason a test cannot fail first.** Where the implementer
  reports why a new test cannot fail before the code, for instance because today's behaviour already
  satisfies it, the command takes that reason. It no longer sends the report back or lists the test as
  missing in the hand-over.

## 0.34.0 — 2026-11-16

Plugin versions in this release: `pyhouse-universal` 0.26.0 (from 0.25.0); `pyhouse` 0.2.0,
`pyhouse-hex` 0.15.0, `pyhouse-flat` 0.13.1, `pyhouse-git` 0.10.1 and `pyhouse-delivery` 0.6.0 are
unchanged.

### Breaking

- **`/pyhouse-universal:code-review` and the `pyhouse-reviewer` subagent are removed.** The catalogue no
  longer ships an audit of code against its rules: it was run almost never, and a run over code written
  with the skills loaded found no significant departure from them. What to do:
  - Remove any call to `/pyhouse-universal:code-review`, and any delegation to `pyhouse-reviewer`, from
    your agent instructions, commands and scripts; after upgrading they name a command and an agent that
    no longer exist.
  - To review a change before it lands, use `/pyhouse-universal:change-review`, which reviews it for
    what it breaks and cites a skill where a failure breaks an obligation one states.
  - For a one-off audit of a tree against the catalogue, run the reviewer from the 0.33.0 release: check
    out the `v0.33.0` tag and start Claude Code with `--plugin-dir` pointing at that checkout's
    `plugins/pyhouse-universal`.
  - Nothing now checks a commit message's type against its diff after it is written. `/commit` still
    chooses the type from the staged diff, and the `commit-msg` hook, where you installed it, still
    checks the message's shape.

### Changed

- **`/pyhouse-universal:change-review` given paths or a whole tree asks for the change.** It used to offer
  the audit; it now says that paths are not a change and asks for the range or ref that holds one.

## 0.33.0 — 2026-11-14

Plugin versions in this release: `pyhouse-delivery` 0.6.0 (from 0.5.0); `pyhouse` 0.2.0,
`pyhouse-universal` 0.25.0, `pyhouse-hex` 0.15.0, `pyhouse-flat` 0.13.1 and `pyhouse-git` 0.10.1 are
unchanged.

### Added

- **A spec now says when it has been implemented.** A spec's status goes from `draft` to `ready` to
  `implemented`. `/pyhouse-delivery:implement` sets `Status: implemented` in a commit of its own on the
  change's branch at the hand-over, after the review and the round of fixes, so the spec reaches your
  mainline as implemented only when the change does. On the mainline, an implemented spec has landed
  and a ready one has not. A run that stops before the hand-over leaves the spec ready. Specs
  implemented before this release still read `ready`; set them by hand if you want the status to hold
  for them too.

### Changed

- **`/pyhouse-delivery:implement` refuses an implemented spec.** As with a draft, it stops: a further
  change to what an implemented spec delivered is a spec of its own.
- **An index of specs you already keep is kept in step.** Where your specs directory has an index of the
  specs, such as a table with their statuses, `/pyhouse-delivery:spec` adds the new spec's row when it
  writes the draft and updates it when the spec is ready, and `/pyhouse-delivery:implement` commits the
  row with the spec and moves it to implemented with the status. Where you keep no index, none is made:
  the status lines in the specs are the index.

## 0.32.0 — 2026-11-13

Plugin versions in this release: `pyhouse-delivery` 0.5.0 (from 0.4.1); `pyhouse` 0.2.0,
`pyhouse-universal` 0.25.0, `pyhouse-hex` 0.15.0, `pyhouse-flat` 0.13.1 and `pyhouse-git` 0.10.1 are
unchanged.

### Changed

- **The live check asks for your consent once, before the build.** `/pyhouse-delivery:implement` now
  works out, before any code is written, what its live check would start, stop, recreate, write to,
  call or read a secret from, and asks about it in its first message, together with its other
  questions. Your answer holds for the whole change, the round of fixes included; you are asked again
  only about something beyond it. Name in your agent instructions which environments a change may use
  freely, and the question about them goes away.
- **Credentials for the live check are no longer asked for piece by piece.** The implementer takes them
  from what your project keeps for its checks — a test fixture, a seed, a documented local default — or
  creates them in an environment it started itself. It never reads a file of secrets. What only you can
  do comes to you once, as one script to run, in that same first message where it is known then.
- **Adding a decision record or tightening a check no longer stops the run.** A new decision record, and
  a rule that only makes a guarding check stricter, such as the architecture test, are now free and are
  read by the review in the diff. A record that supersedes or contradicts an existing one, an exemption
  added to a check, and a rule changed or removed still stop and ask you first.

## 0.31.1 — 2026-11-11

Plugin versions in this release: `pyhouse-delivery` 0.4.1 (from 0.4.0); `pyhouse` 0.2.0,
`pyhouse-universal` 0.25.0, `pyhouse-hex` 0.15.0, `pyhouse-flat` 0.13.1 and `pyhouse-git` 0.10.1 are
unchanged.

### Fixed

- **The implementer now checks its own work, as 0.4.0 promised.** In 0.4.0 `/pyhouse-delivery:implement`
  still ran your gate itself, and the live check started a fresh agent with none of the context the code
  was written in. Now the implementer ends its build, and its round of fixes, only once its own full
  gate run passes and, where the change shows only in a running process, its own live check has seen it
  working. A question it asks midway — consent to touch something others use — continues the same agent
  with your answer instead of starting it again.

### Changed

- **A run can now stop on a failing gate before the review.** The implementer fixes what its gate run
  shows failing and runs it again, at most three full runs per step, the live check counting its own
  runs the same way. A third run still failing ends the step, and the change comes back to you with
  that output and what was tried. A failure your change did not cause — the failing tests also fail
  when rerun alone on the branch's base, in a separate worktree — or one your environment causes, such
  as a missing container runtime, comes back to you as a question instead of being fixed. No test is
  skipped or marked as expected to fail to get the gate green.

## 0.31.0 — 2026-11-11

Plugin versions in this release: `pyhouse-delivery` 0.4.0 (from 0.3.0), `pyhouse-universal` 0.25.0
(from 0.24.0), `pyhouse-git` 0.10.1 (from 0.10.0); `pyhouse` 0.2.0, `pyhouse-hex` 0.15.0 and
`pyhouse-flat` 0.13.1 are unchanged.

### Breaking

- **A spec has no acceptance criteria any more; it says in words what must become true.** A feature's
  spec keeps Goal, In scope / out of scope — which now carries the old **Where the code goes** as one
  `Code:` line — and Contracts, and these are frozen once the spec is ready, together with a fix's
  Symptom. **Behaviour and failures** is the list the tests are written from, and may be refined during
  the work. **Tests** and **Acceptance criteria** are gone. Two optional sections take their place: **How
  to see it working**, in words and without commands, only where the change shows only in a running
  process; and **Steps for the person**, each step as the command or script you run, marked before or
  after landing. Before any code, `/pyhouse-delivery:spec` checks what the spec says about today's
  system — a fix's cause reproduced or read in the code, a feature's assumptions set against the code
  and data — instead of running criteria; a spec is ready once you have accepted it and those checks
  held. What to do:
  - A spec that is still a draft: drop its Tests and Acceptance criteria sections, fold **Where the
    code goes** into a `Code:` line under In/Out, move any step of yours into **Steps for the person**,
    and keep a stand-only check, if you want one, as a sentence under **How to see it working**.
  - A spec already marked ready under 0.3.x: implement it before upgrading, or reopen it and rewrite it
    as above. Under 0.4.0 its criteria are not run by anything — neither their tests nor the stand.
  - Whatever your `CLAUDE.md` says about the environment acceptance criteria run in, and how long a
    check may take, is no longer read. Restrictions on environments and shared services stay useful:
    the implementer reads them.
- **`/pyhouse-delivery:implement` runs one implementer agent; `delivery-tester` and `delivery-prover`
  are removed.** Nothing to change in your project unless its instructions name those two agents —
  remove them there. A run now looks like this:
  - For a feature, the implementer writes the tests from the spec before any code, sees each fail for
    the right reason, runs your guarding checks — such as the architecture test — on them, and commits
    them as the tests' base; then the code. For a fix, the regression test failing on today's code
    comes first. There is no skeleton step.
  - Your gate runs in full at most twice, then `/pyhouse-universal:change-review`. Where the change
    shows only in a running process, the implementer starts the fewest services that show it, checks it
    through their public surface and logs, and stops them.
  - Nothing is declared any more. What is frozen — your guarding checks, decision records, what a test
    written before the code asserts, the spec's goal, scope and contracts — is caught by a diff, and an
    edit to it is a stop unless you agreed. A weakened assertion goes to you, never to the fix round.
  - Before any command touches an environment others use, a shared service or a secret, you are asked,
    and told everything the command starts, stops or recreates.
  - One round of fixes takes the important findings the change caused, a failed gate and a failed live
    check; a finding that predates the change is handed to you as open. Fixes are committed as fixups
    where your repository folds them.
  - Every check comes back as its command and output. The merge body says what changed and why, the
    decisions the spec did not make, your steps not yet done, the review's outcome line and only the
    findings not fixed — no acceptance table and no list of declared edits.
- **`/pyhouse-universal:change-review` reviews in one run, with no second run trying to refute the
  findings.** Every finding is printed with its scenario, its severity and whether it predates the
  change; a wrong one is answered by whoever fixes the change, or by you. The outcome line is now
  `Review (contracts, failure paths, tests): <N> findings (<I> important).` — anything that reads the
  old line's refuted and confirmed counts has to change.

### Fixed

- **Folding fixups no longer moves the branch onto the current mainline.** `git-branching` rule 4 now
  folds onto the point the branch left from — `git rebase -i --autosquash $(git merge-base
  origin/<mainline> HEAD)` — and checks with `git diff` that the tree is the one the branch's checks
  already saw; a fold that changed it has the checks run again. The old spelling replayed the branch
  onto the mainline as it stood, landing code no check or review had seen. Bringing the mainline in is
  the merge's job.

## 0.30.0 — 2026-11-07

Plugin versions in this release: `pyhouse-delivery` 0.3.0 (from 0.2.1); `pyhouse` 0.2.0,
`pyhouse-universal` 0.24.0, `pyhouse-hex` 0.15.0, `pyhouse-flat` 0.13.1 and `pyhouse-git` 0.10.0 are
unchanged.

### Breaking

- **An acceptance criterion now comes in two kinds, and a test is the default.** A *test criterion*
  states a property as the result a test asserts. Its test is written and committed before the code,
  and the criterion is met when that test passes on the change's last commit and asserts what it did
  when it was written. A *stand criterion* — an action run in your environment — is written only with
  its reason: behaviour at real volumes, a real external system, rollout and configuration, or what no
  test asserts on, such as a log line. A feature of a project that runs as a process keeps a fixed
  stand block of its start, its main path on real input and its logs; where the process runs to
  completion, its start and main path are one run. A library's criteria are all tests, and a fix takes
  no stand block. What to do:
  - A spec that is still a draft: rewrite its criteria to the new template — each one either a test
    criterion or a stand criterion with its reason — before `/pyhouse-delivery:spec` marks it ready.
  - A spec already marked ready under 0.2.x: either implement it before upgrading, or reopen it with
    the person who owns it and rewrite its criteria. Under 0.3.0 every criterion it states as a stand
    action, other than the start, main path and logs block, is read as needing a reason it does not
    give.
- **`/pyhouse-delivery:implement` runs its steps differently.** Nothing to change in your project, but
  a run now looks different:
  - The tester writes the tests for every feature, contracts or not, including the test behind each
    test criterion, and says which test answers which criterion. The skeleton step lays nothing where a
    feature adds no name.
  - Your project's full gate runs at most twice: once after the code, and once after the round of
    fixes. The step agents run only the tests they wrote or touched. A failure in a full run is
    treated as a defect, never as a flaky test to run again.
  - You are asked once, after the review and before acceptance: which runs that write, cost money or
    call a real system may go ahead, your own steps, and whether the environment is free. You are not
    asked again in the round of fixes unless something changed.
  - A step of yours that edits a file the agent may not read, such as one holding secrets, is handed to
    you as a script. It adds only what is missing, prints names and never values, and is safe to run
    twice.
  - Before anything is written to the environment, the prover checks what you prepared, where it can
    do so without reading a secret. Otherwise it starts one component first.
  - The prover checks a test criterion by running its test and reading that test's diff since it was
    written. An edit that loosens an assertion, deletes a case or changes an expected value fails the
    criterion unless you agreed to it. After a fix that changed code running in the environment, the
    stand block is run again.

## 0.29.1 — 2026-11-06

Plugin versions in this release: `pyhouse-delivery` 0.2.1 (from 0.2.0); `pyhouse` 0.2.0,
`pyhouse-universal` 0.24.0, `pyhouse-hex` 0.15.0, `pyhouse-flat` 0.13.1 and `pyhouse-git` 0.10.0 are
unchanged.

### Fixed

- **The merge commit body `/pyhouse-delivery:implement` hands over opens with the spec's goal, not its
  path.** It used to open with the spec's file path wherever the repository keeps specs. A spec is a
  working document: it is rewritten as the work moves, so a commit that cites it points a later reader
  at text that has changed or is gone. That contradicted `git-commit-message`'s rule that a message
  cites only what the repository keeps for good. The path is now written only where your repository
  says its specs are kept for good. Nothing to do on upgrade. A body you already drafted with the path
  in its first line can be landed after replacing that line with the goal in one line.

## 0.29.0 — 2026-11-05

Plugin versions in this release: `pyhouse-delivery` 0.2.0 (from 0.1.0), `pyhouse-universal` 0.24.0
(from 0.23.0); `pyhouse` 0.2.0, `pyhouse-hex` 0.15.0, `pyhouse-flat` 0.13.1 and `pyhouse-git` 0.10.0
are unchanged. Nothing is removed or reversed.

### Added

- **`/pyhouse-delivery:implement`, which builds one ready spec end to end.** Give it the path of a spec
  that `/pyhouse-delivery:spec` marked ready. It works through three step agents:
  `delivery-implementer`, `delivery-tester` and `delivery-prover`. The steps, in order:
  - For a spec with contracts, a skeleton that lays the names with no new behaviour. A function that
    already exists keeps its body.
  - Tests written before the code, each seen failing for the right reason. For a fix, this is the
    regression test the spec names.
  - The code itself.
  - Your project's gate, run once.
  - A diff of every protected path, against the commit the spec reads as ready at and the commit that
    holds the tests.
  - `/pyhouse-universal:change-review`.
  - Acceptance against the spec's criteria.
  - One round of fixes, rechecked once.

  At the end it shows the body of the merge commit: the answer to each review finding, the acceptance
  table and every declared edit. It does not merge, push or open a request. Before the run starts, it
  asks you to approve each criterion that writes to an environment, costs money or calls a real
  external system, and each step the spec makes yours. A criterion you did not approve is reported as
  not run. Where your `CLAUDE.md` does not name the tests directory, the guarding checks, the gate
  command or the environment, it asks once and uses the answers for this run only. It writes nothing
  into your instructions.
- **The `delivery-change-contract` skill, the rules for what an implementation may touch.** Every
  artifact is in one of three modes:
  - **free** — the change's own code;
  - **declared** — code outside the packages the spec names, any edit to a test that already existed,
    the form of a test written before the code, and a gap the spec leaves;
  - **frozen** — what a test written before the code asserts, the spec's meaning, its criteria,
    decision records, and the checks that guard the repository, such as the architecture test, the
    linter and type checker configuration, and CI.

  An edit is caught by a diff from a fixed commit, not prevented. An undeclared edit is reported. An
  edit to a frozen artifact stops the change until you agree to it. The skill loads on its own when you
  ask an agent whether an implementer may edit a test, loosen a check or fill in a name the spec leaves
  open.
- **`/pyhouse-universal:change-review` takes `--tests-at <ref>`** (`pyhouse-universal`). Use it when a
  change commits its tests before its code. Tests present at that commit are judged as tests that
  already existed. Any edit to them is classified as a change of form, a weakened assertion or a
  correction, instead of disappearing into a new file. `/pyhouse-delivery:implement` passes it for you.
  Without the flag the review behaves as before.

### Changed

- **Running acceptance criteria now waits for your approval as well** (`delivery-spec` rule 11). Rule
  11 already asked before a check that writes to an environment, costs money or calls a real external
  system while the spec is written. It now asks the same before such a criterion is run against the
  code. Without your approval the criterion is reported as not run.

## 0.28.0 — 2026-11-04

Plugin versions in this release: `pyhouse-delivery` 0.1.0 (new), `pyhouse-universal` 0.23.0 (from
0.22.1), `pyhouse-git` 0.10.0 (from 0.9.0), `pyhouse` 0.2.0 (from 0.1.0); `pyhouse-hex` 0.15.0 and
`pyhouse-flat` 0.13.1 are unchanged. Nothing is removed or reversed.

### Added

- **`/pyhouse-universal:change-review`, a review of what a change breaks.** Run it on a branch before
  it lands, with no argument (the branch against its mainline) or with a range or ref. It works in any
  project and on any stack. It looks for three things: a contract other code relies on that the change
  alters, a failure path nothing catches, and a test that would not notice the change being wrong.
  Every finding names the input, the path it takes and the wrong result. A second, separate pass then
  tries to refute each finding, and only what survives is printed, with an outcome line for the merge
  commit. After fixing, run it once more with `recheck`. That reads only the fix diff, and there is no
  third round. `/pyhouse-universal:code-review` is unchanged: it still audits conformance to the
  catalogue and hunts no bugs, and it now points at `change-review` for those.
- **`pyhouse-delivery`, a plugin for how one change is specified before it is built.** Its first
  command is **`/pyhouse-delivery:spec`**. Give it a sentence or two about the change, or the path of a
  draft to finish. It writes the spec with you: it asks only what the code and your decision records
  cannot answer and shows you the draft before checking anything. Then it checks every acceptance
  criterion before any code exists. Decision records are checked by reading them, an assumption about
  an external system by a real request, a preparation step by running it in the environment the
  criteria run in, and a name not yet built against the spec's contracts. The spec is marked ready
  only once every check has passed. The command asks before any check that writes to an environment,
  costs money or calls a real external system. It commits nothing.
  - **The rules behind it are the `delivery-spec` skill**: a fix's short form, contracts limited to
    what something outside the implementing component depends on, a criterion as an action and the
    result it must produce, and a ready spec's criteria changed only with the person's consent. The
    skill is hidden from the `/` menu, so reach it through the command. It still loads on its own when
    you ask an agent for a spec or acceptance criteria, and it asks before a check that writes either
    way.
  - **Installing it.** `pyhouse` 0.2.0 depends on `pyhouse-delivery`, so a new install of `pyhouse`
    brings it. If you already have `pyhouse` and the new plugin is not there after updating, install
    it with `claude plugin install pyhouse-delivery@pyhouse`. It depends only on `pyhouse-universal`,
    so the same command installs it on its own. `/pyhouse:setup` does nothing new for it yet.

### Changed

- **A bug fix starts with a test that fails on it** (`test-principles`, new *A defect's test*). The
  test fails on the code before the fix, on the defect's own symptom, and the fix turns that same test
  green. Where no test in the suite can reach the defect, for example one that shows only against a
  real external system, the fix's commit message says so and names the check that would have caught
  it. A comment in the code or a skipped test is not a substitute.
- **A fix's commit body names the check the defect got past** (`git-commit-message`). Where a test or a
  review should have caught it, the body says which one did not. A fix that nothing could have caught
  still needs no body.
- **A column read from a schema another program owns is declared with the owner's type**
  (`persistence` rule 23, and `test-principles` *Datastore contract* rule 8). The type is read from the
  owner's schema, its migrations or a running copy's catalogue, never inferred from what the reading
  code expects. A test suite builds that schema from your declaration, so a wrong type passes every
  test and fails only against the real store. The usual case is an enum the owner keeps as a database
  type, declared as text.
- **For skill authors: `user-invocable: false` is now allowed** (`meta-skill-author`), on a skill a
  command walks the person through, where the skill invoked by hand would do the work without them. A
  gate the person must pass still belongs in the skill, because the skill loads without the command.
  claude.ai and the Skills API reject the field, so strip it, with `paths`, before publishing there.

## 0.27.0 — 2026-11-03

Plugin versions in this release: `pyhouse-git` 0.9.0 (from 0.8.1); `pyhouse` 0.1.0,
`pyhouse-universal` 0.22.1, `pyhouse-hex` 0.15.0 and `pyhouse-flat` 0.13.1 are unchanged. Nothing is
removed or reversed.

### Changed

- **Commit message bodies are now wrapped at 72 characters.** Git never wraps a message, so a body
  written as one long line per paragraph runs off the edge of `git log`, graph views and emailed
  patches. `git-commit-message` used to limit only the subject. It now also wraps the body, and a
  prose footer such as `BREAKING CHANGE:`, at 72 characters. This is a separate limit from the
  subject's, so a repository that keeps subjects to 50 does not get 50-character bodies. Some lines
  stay whole because wrapping cannot shorten them: a URL, path or identifier on its own line,
  indented code or output, and a one-line trailer such as `Refs:` or `Signed-off-by:`.
  - **Your repository's own width still wins.** That can be a width set in a tool's configuration, or
    a history whose bodies are consistently another width or never wrapped. A history with mixed
    widths counts as no setting, and 72 applies.
  - **`/commit` reads the history's line width** along with the scopes and casing it already read, so
    commits it writes match what is already there.
  - **Squash merges.** Under a squash merge, whichever text becomes the commit body is wrapped the
    same way: the request's description, or the squash message.
- **The commit-msg hook does not check body width, and its behaviour is unchanged.**
  `/install-commit-hook` now says this under "What this does not cover". A hook already installed
  needs no update, and a body that is not wrapped is still accepted at commit time.

## 0.26.0 — 2026-11-02

Plugin versions in this release: `pyhouse` 0.1.0 (new), `pyhouse-universal` 0.22.1 (from 0.22.0);
`pyhouse-hex` 0.15.0, `pyhouse-flat` 0.13.1 and `pyhouse-git` 0.8.1 are unchanged. Nothing is removed
or reversed.

### Added

- **`pyhouse`, a plugin that installs the whole catalogue.** It holds no skills of its own and depends
  on the other four, so `claude plugin install pyhouse@pyhouse` brings `pyhouse-universal`,
  `pyhouse-hex`, `pyhouse-flat` and `pyhouse-git` in one step. Reach for it unless you know you want a
  subset. The plugins lean on each other past their declared dependencies: the architecture chooser
  routes to both families, the families point at each other's skills, and the code review checks
  commit messages only when `pyhouse-git` is there. A subset still installs and works, with those
  references left dangling. If you already have the plugins installed one by one, nothing changes until
  you add it.
- **`/pyhouse:setup [hex | flat]`, one command that sets a repository up.** Run it once at the root of
  a repository, new or existing. It runs the existing setup commands in order:
  1. offers `/init` where the repository has code but no `CLAUDE.md`;
  2. settles the architecture family from its argument, or asks, offering `/choose-architecture` for a
     new service;
  3. runs `/pyhouse-universal:adopt`;
  4. runs `/pyhouse-git:adopt`, which still asks you to confirm the mainline, the merge method and the
     branch-name pattern;
  5. runs `/pyhouse-git:install-commit-hook`.

  It writes nothing of its own and leaves everything uncommitted, and running it again updates the
  sections it wrote. Each of those commands still works on its own. It does not set the skill-listing
  budget.

## 0.25.0 — 2026-10-14

Plugin versions in this release: `pyhouse-universal` 0.22.0 (from 0.21.1), `pyhouse-hex` 0.15.0 (from
0.14.1); `pyhouse-flat` 0.13.1 and `pyhouse-git` 0.8.1 are unchanged. Nothing is removed or reversed.

### Changed

- **What an outbox relay owes is now a universal rule, `at-least-once-delivery` rule 6.** Until now it
  was a paragraph in `hex-persistence`, so a flat service, or a project without `pyhouse-hex`, had no
  rule for its relay and a review had nothing to check it against. The obligations are the same in
  every family: each recorded effect is delivered at least once under the record's own id, marked
  delivered only once the receiver has acknowledged it, and kept in no particular order unless the
  relay holds a key's later records back behind a failed one. Two points are now stated outright:
  - *The receiver's acknowledgement is awaited.* The receiver is whoever the relay hands the effect
    to — a broker confirming the publish, an endpoint answering success. A client that has only
    accepted the send into its buffer has not acknowledged anything. If your relay marks a row
    delivered as soon as the send call returns, check it.
  - *The id travels as the receiver's idempotency key wherever it accepts one.* A receiver that accepts
    no key may see an effect twice; that is the cost of at least once, and nothing on the sending side
    removes it.
- **`at-least-once-delivery` now fires on the sending side as well.** It loads when a program relays an
  effect it recorded with a committed write, and its hard stops no longer send that work elsewhere.
  Whether an effect after a write needs recording at all is still `exception-catalog`'s decision.
  Publishing straight after the write with nothing recorded, where losing the effect costs something,
  stops there. An operation idempotent under redelivery may still fail whole instead. A relay that polls
  its own outbox table is a sender under rule 6, not a reader of a source with no delivery state.
- **`hex-persistence`'s unit-of-work file now covers the unit of work alone.** Its templates are
  unchanged, and the relay's paragraph is replaced by a pointer to rule 6. `hex-application` and
  `hex-architecture` point to the same rule.

## 0.24.1 — 2026-10-12

Plugin versions in this release: `pyhouse-universal` 0.21.1 (from 0.21.0), `pyhouse-hex` 0.14.1 (from
0.14.0), `pyhouse-flat` 0.13.1 (from 0.13.0); `pyhouse-git` 0.8.1 is unchanged. No obligation changes.

### Changed

- **The HTTP test templates stub with httpx2's own `MockTransport`, not respx.** respx does not
  intercept httpx2 by itself, and the `pytest-httpx2` layer it needed lets requests reach the real
  network when the plugin is not loaded. Every test template already builds the `httpx2.AsyncClient`
  it hands to the code under test, so the stub is now that client's transport: a handler records each
  request and answers from a queue the test fills, and an unqueued request fails the test even under a
  caller that catches every exception. Nothing leaves the process, and no stubbing library is needed.
  - *A project already on respx:* nothing is required; it stays listed under *Other bindings*, through
    `pytest-httpx2` with routes answered by `.respond(...)`.
  - *A new project:* drop `respx` and `pytest-httpx2` from the development dependencies.
  - *A credential refresh test:* the login requests go through the same stub, so their answers are
    queued in the order the flow sends them.
- **httpx2 takes a floor, `httpx2>=2`.** 2.0 is its first release with the client API; the only earlier
  one is an empty placeholder. Starlette's `testclient` now imports httpx2 and deprecates httpx, so a
  FastAPI service carries httpx2 either way.
- **`test-principles` *Intercepting HTTP* is worded for either kind of stub.** A stub covers every
  request from before the first one: a transport stub covers the client it is handed, a patching
  library is active for the whole test. A sequence test pins every request's method and URL from the
  stub's record, and no test requires every queued answer to be used.

## 0.24.0 — 2026-10-11

Plugin versions in this release: `pyhouse-universal` 0.21.0 (from 0.20.0), `pyhouse-hex` 0.14.0 (from
0.13.0); `pyhouse-flat` 0.13.0 and `pyhouse-git` 0.8.1 are unchanged. Nothing is removed or reversed.

### Added

- **`at-least-once-delivery` says which delivery guarantee its rules bind.** At least once is what they
  bind, and a client default that acknowledges before the effect — a task queue acknowledging before the
  task runs, offsets committed on a timer — gives less; rule 1 is what corrects it. At most once is a
  choice only where losing a unit costs nothing, made and recorded as that choice, and rules 4 and 5
  still bind it. A broker's exactly-once holds inside the broker and removes no rule: an effect applied
  once is at-least-once delivery with an idempotent effect. If your consumer relies on a client's
  default acknowledgement, check it against rule 1.
- **A hex service driven by a queue now tests its redelivered create.** `hex-test-application-handler`
  gains a coverage group for a handler a consumer calls: the same command handled twice returns the
  unit's id, raises nothing and leaves one entity, and the create test asserts the command's id. Its fake
  repository's `create` does nothing when the id is already stored, checked before any natural key, as
  the real insert does. `hex-test-repository-contract` pins that a second entity under the first's id
  changes nothing while a natural-key conflict still raises. A review will ask for these tests on a hex
  consumer; a service whose creates come only from requests is unaffected.

## 0.23.0 — 2026-10-11

Plugin versions in this release: `pyhouse-universal` 0.20.0 (from 0.19.0), `pyhouse-hex` 0.13.0 (from
0.12.0), `pyhouse-flat` 0.13.0 (from 0.12.0), `pyhouse-git` 0.8.1 (from 0.8.0). No skill is removed or
renamed and no rule is reversed, so code that followed 0.22.0 keeps working. Three things are still
worth doing when you upgrade:

- **If a flat consumer copied the containment template, fix it.** That template caught a run's
  failure, logged it and went on. In a queue or stream consumer, that acknowledges a failed message and
  loses it. The template now belongs to the loop alone. A consumer returns a failed unit for
  redelivery (`flat-entrypoint` rule 15, `at-least-once-delivery` rule 1).
- **Run `/install-commit-hook` again** to pick up the new `commit-msg` hook. It copies the hook into
  your repository, so an installed copy keeps the old behaviour until you replace it.
- **Update any citation of a `hex-application` rule number.** Command handler rules 3–8 are now 1–6,
  and query handler rules 3–7 are now 1–5. Rules 1–2 of each now form a single *DTOs and the handler
  surface* subsection. The rules say what they said before. Only the numbers moved.

### Added

- **`at-least-once-delivery`** (`pyhouse-universal`) states what a program owes a unit of work that
  another party delivers until it is acknowledged, whether from a queue or stream consumer or from a
  webhook receiver. A unit is acknowledged only once its effect is committed, and a failed one is
  returned. Redelivery is bounded and ends in a dead letter an operator can read, and the count is
  never held in the process. A redelivery changes nothing. Arrival order is never taken as the
  record's order. A third party's signature is checked over the raw body before the body is parsed.
  Use it for any consumer or webhook in any architecture. The rules used to be stated only in the flat
  family. One new obligation reaches hex services: a create driven by a delivered unit does nothing on
  a conflict on its own id, and every other unique constraint still refuses (`hex-persistence`
  `REPOSITORY.md` rule 8). A review will now ask for this on a hex consumer.
- **`python-cli`** (`pyhouse-universal`) covers a command-line interface: a CLI tool, or a command
  added to a service of either family. Each command stays thin over one typed function. Exit codes are
  mapped once at the boundary, and only success exits zero. An unexpected exception keeps its
  traceback. Commands never import one another. The command line is the tool's published surface. The
  CLI is tested in process through the library's runner. The template is bound to typer, with click
  and argparse under *Other bindings*. A CLI tool now declares one console script naming its app
  instead of one per command (`python-toolchain`, `flat-project-setup`). `architecture-choice`
  explains how to tell a CLI tool from a service that a command triggers.
- **`persistence` rule 3: one authoritative store per record.** A cache or an index on another store
  may hold a copy that can be lost and rebuilt. Two copies that both accept writes are not allowed.
  This used to be stated only for hex aggregates, and it now holds in a flat service too.
- **`persistence` rule 20 states where a migration chain is rooted.** A new chain starts at its first
  real revision. A baseline exists only over a schema that already exists. It is frozen by hand, and
  the stores that already have that schema are stamped with it. `flat-project-setup` and
  `hex-project-setup` each used to state this in their own words, and the two had drifted. They now
  keep only the Alembic spelling and point here.

### Changed

- **The HTTP templates use `httpx2` in place of `httpx`, and the stubs use respx through
  `pytest-httpx2`.** httpx has had no stable release since 0.28.1. httpx2 continues it under a renamed
  import and keeps every name the templates use. No rule changes.
  - *A project on httpx:* nothing is required. httpx stays under *Other bindings*. respx intercepts
    httpx without the plugin.
  - *A new project:* install `httpx2`, and add `pytest-httpx2` beside `respx` as development
    dependencies (`flat-project-setup`, `hex-project-setup`). respx itself still pulls in httpx, but
    only for tests.
  - *Stubs:* routes are answered with `.respond(...)`, because respx refuses an `httpx2.Response`.
  - *Hex tests:* they take the plugin's `httpx2_mock` fixture.
  - *Flat tests:* `flat-test-service-client`'s conftest enters `respx.mock(..., using="httpcore2")` and
    loads the plugin by name in `pytest_plugins`. That keeps it working when plugin autoloading is off.
  - *If your CI sets `PYTEST_DISABLE_PLUGIN_AUTOLOAD`:* the hex form fails as a missing `httpx2_mock`
    fixture rather than reaching the network. Load the plugin explicitly, for example with
    `-p pytest_httpx2`.
- **The flat templates no longer carry an ordering stamp or a webhook payload.** `Foo` carries its key
  and data only. The `as_of` column, the guarded upsert, the stamp-based out-of-order test,
  `FooChangePayload` and its `changed_at` are gone. The webhook route takes `FooPayload`.
  - The obligations are unchanged and are still rules: a redelivery changes nothing, and an older write
    never replaces a newer one (`persistence` rule 16).
  - Where your source stamps its records, the guard is still required, and `flat-test-persistence`
    still asks for its out-of-order test.
  - If your project copied the stamp, keep it. It is what rule 16 asks for there.
- **`when_to_use` is folded into `description`.** Each of the twenty skills that carried it has the
  text appended to its `description` with the same ` - ` join Claude Code's listing uses, so every
  skill lists exactly as before. `meta-skill-author` no longer has skill authors write the field.
  `description` alone may run to 1,536 characters. A skill of your own that still has `when_to_use` is
  read as before.
- **The README explains the skill-listing budget.** The catalogue takes most of Claude Code's budget,
  so some skills are listed by name only. Set `skillListingBudgetFraction` in the project's
  `.claude/settings.json` to raise it: the default is `0.01`, and `0.02` lists the whole catalogue.
  `/pyhouse-universal:adopt` does not write this setting for you.
- **`python-style`'s comment rule covers every file the project writes by hand.** That includes
  `pyproject.toml`, Dockerfiles, compose files, CI workflows, hook configurations and scripts, and a
  review will now flag comments in them. Comments a tool generated, such as in `alembic.ini` after
  `alembic init`, are exempt.
- **`python-versioning` rule 13 says which tag names a release and how an aggregate version moves.**
  This was previously written only in `/release`.
- **The `commit-msg` hook checks the message git will actually store.**
  - It follows `commit.cleanup`, and checks whether an editor ran.
  - Under `-m` and `-F`, a `#` line straight after the subject is now kept and rejected. It used to
    pass.
  - A type is accepted in any case (`Feat`, `FEAT`), and so is a configured `types` list.
  - A `--cleanup` flag or a `core.commentChar` other than `#` is invisible to the hook. Set
    `commit.cleanup` instead.
- **`/commit` stages first and commits only the paths you named.** It reads the staged diff, so a
  secret in a new, untracked file is now caught. It unstages its own staging when it stops. It commits
  with the paths after `--`, so anything you had already staged stays staged and out of the commit,
  and the report names it.
- **`/release` and `/release-notes` find the last release by its tag pattern.** A deploy or
  environment tag pushed after a release no longer becomes the start of the range.
- **How to find a repository's merge method moved from `git-commit-message` rule 9 to `git-branching`
  rule 2.** The fixup and autosquash commands now sit beside `git-branching` rule 4.

### Fixed

- **`hex-application`:** `caller_id` is the first field of every command, and of a query only when the
  caller scopes it. `hex-restapi-auth`'s route table now agrees.
- **`hex-restapi-auth`:** the JWKS key cache moved out of the adapter and into the client it is built
  on.
- **Hex settings:** every hex settings class that carries a secret hides its input in validation
  errors.
- **`hex-conventions`:** the store profiles no longer describe a generator that does not exist, or a
  fallback to a stub that crashes at startup.
- **`python-packaging` rule 9:** it no longer forbids the import its own carve-out 1 requires.
- **`architecture-choice`:** its lists of the universal skills that still bind no longer leave out
  `persistence`, `coupling` and `python-container-image`.
- **Hard stops:** those that routed only to a family now also name the project's own layout, for a
  project with no family plugin.
- **`/pyhouse-universal:adopt`:** it leaves the package row out whenever no argument names the family.

## 0.22.0 — 2026-10-11

Plugin versions in this release: `pyhouse-universal` 0.19.0 (from 0.18.0), `pyhouse-hex` 0.12.0 (from
0.11.1), `pyhouse-flat` 0.12.0 (from 0.11.0), `pyhouse-git` 0.8.0 (from 0.7.0). Every plugin carries a
break; below 1.0.0 each takes a minor. The catalogue is now written for Claude Code alone.

### Breaking

- **`flat-test-run-function` is renamed `flat-test-entrypoint`.** It is the test counterpart of
  `flat-entrypoint`, as `flat-test-persistence` is of `flat-persistence`; what it says is unchanged.
  Wherever your project names the skill — an instructions file, a command, a review setup — write the
  new name.
- **The adopt commands write `CLAUDE.md` only.** `/pyhouse-universal:adopt` and `/pyhouse-git:adopt`
  no longer write `AGENTS.md` or name skills without their plugin prefix. A section they wrote into an
  `AGENTS.md` that `CLAUDE.md` imports is still found and updated in place, so nothing is needed there.
  If your `AGENTS.md` is imported by nothing, move the section into `CLAUDE.md` before running either
  command again — Claude Code never read it there.
- **A hex partial update no longer carries a field's presence apart from its value.** `hex-application`,
  `hex-restapi-schema`, `hex-restapi-endpoint` and `hex-test-application-handler` drop the `sets_note`
  flag, the presence read from the request body and the test that clears a field: in the templates,
  `None` on an update means "leave unchanged", and nothing more. Code that already distinguishes an
  absent field from a cleared one is not wrong and needs no change; a review simply stops asking for it.

### Changed

- **`meta-skill-author`: `description` no longer has to identify a skill without `when_to_use`.**
  Claude Code reads the two together, so a skill author may put a trigger in either. `Use when …`, the
  trigger first, no bare `: ` and the 1,536-character combined limit still hold.

## 0.21.0 — 2026-10-10

Plugin versions in this release: `pyhouse-git` 0.7.0 (from 0.6.0). `pyhouse-universal` (0.18.0),
`pyhouse-hex` (0.11.1) and `pyhouse-flat` (0.11.0) are unchanged. Nothing in this release breaks a
project already carrying the catalogue.

### Added

- **`/pyhouse-git:release-notes`** — drafts the release note a user reads before upgrading: what
  changed for them, what a break asks of them, what is deprecated. Run it after `/release` has cut the
  tag. It reads the commits with their bodies, the diff of what users touch and the decisions record,
  takes every version number from the manifests, and writes a draft for you to approve into the
  changelog the repository keeps — `CHANGELOG.md` where it keeps none. Where a release tool such as
  release-please or git-cliff owns the notes, it writes no file and hands you the text instead.

### Changed

- **`/pyhouse-git:release` and `git-commit-message` route a release note to the new command**, instead
  of only saying to write one by hand.
- **`/pyhouse-git:adopt` adds a release-note row** to the table it writes, where the repository keeps
  release notes and no tool writes them.

## 0.20.0 — 2026-10-09

Plugin versions in this release: `pyhouse-universal` 0.18.0 (from 0.17.0), `pyhouse-git` 0.6.0 (from
0.5.0). `pyhouse-hex` (0.11.1) and `pyhouse-flat` (0.11.0) are unchanged. Nothing in this release
breaks a project already carrying the catalogue.

### Added

- **`/pyhouse-universal:adopt`** — installing the plugins makes the skills available but does not make
  an agent use them. Run this once in a repository, new or existing, and it writes a short
  `## Python house style` section into the file its agents read (`CLAUDE.md`, or `AGENTS.md` where that
  is the one the repository keeps), naming the skill to load before each kind of Python work. It
  chooses no architecture family; pass the family the code already follows if you want its layout
  skill named too. Running it again updates the section rather than adding a second one.
- **`/pyhouse-git:adopt`** — the same for branching and committing. It works out the repository's
  mainline, merge method and branch-name pattern, asks you to confirm them, and records them in a
  `## Branches and commits` section with the skill to load before branching, committing and
  releasing, plus a line forbidding an agent's authorship trailer. For Claude Code it also sets
  `attribution` to empty in the project's `.claude/settings.json`, so the `Co-Authored-By` and
  "Generated with" lines stop at the source. It offers `/pyhouse-git:install-commit-hook` where no hook
  checks messages yet.

  Both commands leave what they write uncommitted for you to review and commit.

### Changed

- **`python-style`: a comment or docstring cites only what outlives it.** No spec, plan, design draft
  or task list, and no requirement or task number taken from one — even when that document is
  committed beside the code. An issue in the tracker, an entry in a decisions record or a published
  standard may still be cited. Code written with the skill stops citing working documents, and a
  review against it may now report such comments in existing code. It agrees with
  `git-commit-message` rule 10, which already held commit history to the same test.

## 0.19.0 — 2026-10-08

Plugin versions in this release: `pyhouse-universal` 0.17.0 (from 0.16.0), `pyhouse-flat` 0.11.0
(from 0.10.1). `pyhouse-hex` (0.11.1) and `pyhouse-git` (0.5.0) are unchanged. Nothing has to change
when you upgrade.

### Added

- **`python-container-image`** (`pyhouse-universal`) — for a Python program that ships as a container
  image, in either architecture family. Reach for it when you write or change a `Dockerfile` or
  `.dockerignore`, containerize a service, or ask why a container runs as root or takes the whole
  timeout to stop. It covers what goes into the image, who the process runs as, how secrets and the
  build context are kept out, and how the stop signal reaches the process; its template is Docker
  with uv, and a workspace member's build is described beside it. Libraries, and CLI tools installed
  as packages, have no image, so it does not apply to them. `python-workspace` now also says where a
  member's `Dockerfile` goes: in the member's own directory, built with the repository root as its
  context.

### Changed

- **`flat-entrypoint`'s loop now stops when asked** (`pyhouse-flat`). The loop template used to run
  `while True` around a sleep, so only a kill could end it. Now the termination and interrupt signals
  set a stop request, installed before anything is built and checked before each run: a stop cuts the
  wait between runs short, never interrupts a run in flight, and the process logs one event and exits
  0. Rule 16 says the same, so a review against the catalogue will now report a polling loop that
  does not stop this way.
