---
paths:
  - "plugins/**"
  - ".claude-plugin/**"
---

# Changing a skill or a plugin

`meta-skill-author` and its sibling `CONVENTIONS.md` are the authority for a skill's format. What follows
says what is easy to break, and does not replace them.

## The invariants that are easy to break

**Eight plugins, one-way dependency.** The prefix decides the plugin: unprefixed and `meta-*` →
`pyhouse-universal`; `hex-*` → `pyhouse-hex`; `flat-*` → `pyhouse-flat`. Family plugins depend on
`pyhouse-universal`, so a `hex-*`/`flat-*` skill may reference a universal skill freely. A universal
skill may name a family skill only as an *example* and must still read correctly with that plugin
absent — `pyhouse-universal` has to be installable alone. Hex↔flat references are expected to dangle
(the families are mutually exclusive) and must therefore name the plugin: "`flat-layered`, in the
`pyhouse-flat` plugin". A cross-family reference that carries a rule the referrer *needs* is a defect.

`git-*` → `pyhouse-git`, which stands outside that graph: it depends on nothing and no skill plugin
depends on it, because it is installed in repositories of any language. A `git-*` skill may name a
catalogue skill only as an example and must read correctly with it absent. Since neither side can require the other, a
rule both need is stated in both, worded to agree. There are four instances: a commit which is not a
release does not touch the version, stated by `git-commit-message` from the commit's side and by
`python-versioning` from the number's; and below 1.0.0 a break bumps the minor, stated by
`git-commit-message` beside its type table and by `python-versioning` rule 9; and a release note is
written for the user deciding whether to upgrade — what changed for them, what a break asks, what is
deprecated — never generated from the commit log, stated by `/release-notes` and by `python-versioning`
rule 15; and a tag names exactly one released thing — `<member>-v<version>` per member released
separately, one `v<version>` naming an aggregate where one artifact ships every member, the aggregate
moving by the strongest change that reaches its own users, read at its own number — stated by
`/release` and by `python-versioning` rule 13. None is a duplicate to delete.

`delivery-*` → `pyhouse-delivery`, which holds how one change is delivered — its spec and its
implementation — rather than how its code is written, in a repository of any language. It also holds the
review a change goes through before it lands, with or without a spec. It depends on nothing: it may name
a Python skill or a `git-*` skill only as an example, and must read correctly with it absent, and no
other skill plugin depends on it. The four rules it shares with a Python skill are stated in both,
worded to agree: a fix's regression test is seen to fail on the code being fixed (`delivery-spec` rule 2,
`test-principles` *A defect's test*); a test asserts the result so that a wrong one fails
(`delivery-implementer`, `test-principles` *Assert strength*); and a schema change's reverse is proven
by running the migration chain whole, a single revision earning its own test only where it rewrites or
deletes rows, or refuses to run on some of them (`delivery-spec` rule 5, `persistence` rule 20); and a
test is written for a defect of the program its author can name, kept where that mistake would pass
silently or do harm in production and not where the type check, the build or another test reds on it
before the change ships, and none for what the program does not read or another owner holds —
though a change to such a file lists that file's own check, where it has one — and where it copies a
text it compares the two sources that must agree, or pins the value where the other lies outside the
repository — rows stored, clients and senders deployed — whatever a spec lists (`delivery-spec` rule 5,
`delivery-implementer` step 2, `test-principles` *What earns a test*). None is a duplicate to delete.

`pyhouse-secrets` holds no skill: only a PreToolUse hook that refuses an agent reading a file of secrets
or destroying one, and never refuses naming one (D208). Like `pyhouse-git` it stands outside the graph,
since dotenv files are not Python's: it depends on nothing, and no skill or skill plugin may require
it, so a rule about secrets that a skill needs is stated in that skill and must read correctly with the
hook absent. It refuses by default; the plugin's `mode` option set to `log` only records (D221). `python3` runs it, and
`tools/test_secret_files_hook.py` holds the cases it must allow and refuse — run it after any change to
the hook.

`pyhouse-meta` holds no skill: only `/pyhouse-meta:setup` and `base/`, the files it lays into the repository every task on
a system of several parts starts from, in any language. It depends on `pyhouse-git` and `pyhouse-delivery`, whose rules
its texts point at rather than restate, and nothing depends on it, `pyhouse` included, since most projects have no use
for it (D276). A line of `base/` answers the question a template does: would most such repositories have it, whatever
their product, stack, git host and layout? The project owns the texts once they are laid; `base/scripts/workspace.py`
stays the plugin's, so a change to a form it reads breaks projects that carry it. The texts and the script state the
same forms: change both, and run `tools/test_workspace_script.py`. The templates are named `CLAUDE.template.md` and
`README.template.md` so that no session here loads the first as its own instructions.

`pyhouse` sits above the first six: it depends on each and nothing depends on it, so it may require any of
them and none of them may name it. It holds **no skill and no rule** — only the dependency list that
brings every skill in one install, and `/pyhouse:setup`, which runs the other plugins' setup
commands in order and does none of their work itself. A rule or a step written into it is a second copy
of one its owner already states; it goes in the owning plugin's command instead, and `/pyhouse:setup`
calls that. Its one step of its own raises the skill-listing budget, which only the whole catalogue
overruns, so no other plugin can own it (D205).

**Principle and binding stay separate.** `## Rules` states obligations that survive swapping the
library ("translate the driver's integrity error at the repository boundary"), never mechanisms
("catch `IntegrityError`"). `## Template(s)` carries exactly one stack and its heading names it
(`## Template — SQLAlchemy Core`). Alternatives get 1–3 bullets under `## Other bindings` — never a
second full template; if one is really needed, it is a sibling skill.

**A rule lives in exactly one skill.** The ownership table in `meta-skill-author` assigns naming,
typing/logging, packaging, the error catalogue, data access, boundaries, testing and the architecture choice to
specific owners. Everything else points at the owner. Before replacing a restatement with a pointer,
open the owner and confirm the rule is actually there — a pointer to a rule that was never written is
invisible.

**`description` decides whether a skill fires.** Claude Code matches it against the work at hand and
truncates it from the end at 1,536 characters; `when_to_use` is not used. It opens `Use when …`,
trigger first, one paragraph, no bare `: ` (a colon-plus-space breaks the YAML parse and the skill
silently stops auto-firing), no application-specific names. `paths` narrows auto-activation,
so it globs a layer directory prefixed `**/` (`**/domain/**`) and never appears on a universal skill or
on `architecture-choice`, which must fire on a greenfield tree.

**Placeholders only.** `Foo`/`Bar` aggregates (`Baz` a third, held by a different kind of store), `Qux` an external system the service calls, `myapp` a distribution's own package, `myschema` a
shared library several distributions depend on, `myrepo` the repository root, `myframework` a framework a
rule is about *wrapping*. No placeholder asserts a repository shape — one distribution and no
`myschema` is the ordinary case. Real role, tenant, bucket, queue, database or product names are
banned in every spelling including SCREAMING env-var prefixes. Technology names (`postgres`, `redis`,
`jwt`, `s3`, `dishka`) stay concrete on purpose, except one a rule is about wrapping.

## Source material is evidence, never a model to copy

When the user supplies source code, a repository, a config or any other material as the basis for a
new skill or an extension to an existing one, **that material is a case study, not a subject**. Read it
to find the rule it obeys or violates, then write the rule and forget where it came from. Specifically:

- **Do not carry its names across.** Not its aggregates, services, packages, tables, queues, buckets,
  env-var prefixes, roles or tenants, in any spelling. Map every one onto the placeholder vocabulary
  before a line is written; a name with no placeholder to map onto earns a new row in the
  `CONVENTIONS.md` table, not an exception.
- **Do not reference the project.** No "as in the crawler service", no allusion to its team, its
  history or its layout. A reader outside that project must not be able to tell it existed.
- **Do not let its technology set the scope.** That a sample happens to use a given library, broker,
  framework or vendor SDK is a fact about the sample, never a reason for a skill, a section, a rule or
  a hard stop to exist. The obligation comes first; the technology appears only as the one binding
  under `## Template(s)`, named in the heading, with the alternatives acknowledged under
  `## Other bindings`.

The test before adding anything sourced this way: **would this still be worth writing if the material
had used a different stack?** If the answer is no, the skill is documenting someone's dependency
choice. If yes, but the shape changes, write the version that survives the swap.

**The portability gate in `meta-skill-author` binds everything that ships**, not only a skill: a command, an
agent, a hook and `pyhouse-meta`'s `base/` answer its five questions too, and so does an edit to any of them. A
defect seen in one system is evidence that a rule is needed there, which is not yet that it holds elsewhere.

**A book is such material, and so is a skill generated from one.** It never ships; it is read beside the
owning skill for an obligation the book states and the owner lacks, and a fragment reaches a skill only
past the five filters D207 records — the last being that an agent without the rule is seen to get it
wrong.

**The one instance is fully unwound.** Two skills in the flat family existed only because the
originating source used a particular durable-execution engine. They are gone, and so is the engine:
their obligations are rules in `flat-entrypoint` and `flat-test-entrypoint` that name no vendor, each
in a subsection of `## Rules` that applies only once an engine has been earned, and only where that
engine has what the rule names; no hard stop repeats them, since a rule governs each. The vendor's
spelling of them survived for a while as a sibling binding file and no longer does — it was a vendor
manual the model already knows, standing where the rules only this catalogue can supply have to be,
and at 648 lines it was 22% of the plugin. That is what unwinding a technology-shaped skill looks
like at the end — the rules stay and the vendor leaves entirely. Do not re-set the precedent by
adding another.

`python-style` was the other item and is done: the two bullets that named a DI library and a UUID
package in prose are gone, and its validation-constraint rule is stated as an obligation with the
library named once as an example. The two library names it kept — a structured logger, and a driver
exception in a logging example — left with logging for `python-logging`, which names the logger's
library in the sentence that introduces its one example and uses a driver exception only in the code
example beside its log-once rule, which reads without it.

## Two indexes, kept in step by hand

A skill's coverage is stated in its own frontmatter, and two files restate it:

- `plugins/pyhouse-universal/skills/README.md` — the shipped catalogue index (grouped by family, with
  counts in every heading).
- `plugins/pyhouse-universal/skills/meta-skill-author/CONVENTIONS.md` — the `## Index` section, one
  disambiguating line per skill.

No generator derives either, so both are edited by hand. Adding, renaming or rescoping a skill means
updating both, plus the counts in their headings and in the packaging table, plus the top-level
`README.md` and `CLAUDE.md` — the counts are load-bearing and go stale first.
