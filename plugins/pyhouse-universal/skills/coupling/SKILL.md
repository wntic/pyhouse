---
name: coupling
description: Use when asking whether something should be one module or two — splitting a package, extracting a service, merging two, or why a simple area keeps breaking. Weighs shared knowledge, distance and volatility to place a boundary — not which layer layout a service uses (`hex-architecture`, `flat-layered`), nor module and import mechanics (`python-packaging`). - Should these two packages be one; do we need a contract here or can they share the model; how much structure does this component deserve; a change that keeps cascading into unrelated code; reviewing a diff for knowledge that leaked across a boundary.
---

# Coupling — where boundaries go and what may cross them

The architecture skills in this set take a boundary as given and say what sits on each side, what it is
called and what may import what. This one comes first: **where the boundary goes, how much knowledge
may cross it, and how much design a component on either side is worth.** It holds whatever the
architecture — a hexagonal service, a flat-layered worker, a workspace holding both — and it is loaded
beside the skill that owns the layout, never in its place.

The three dimensions and the rule that balances them are **Vlad Khononov's Balanced Coupling model**,
from *Balancing Coupling in Software Design* (Addison-Wesley, 2024) and
[coupling.dev](https://coupling.dev). The model is his; the wording here is this catalogue's, and where
they differ the book is right. The book also carries what is only touched on here: the numeric form of
the balance, the worked cases, connascence in full.

The model takes in the two older scales instead of replacing them. Constantine and Yourdon's module
coupling, from *Structured Design*, names the kinds of interface: content coupling is what this skill
calls intrusive; common, external and control coupling are functional; stamp is model; data is
contract. Connascence grades within a kind: its static forms (name, type, meaning, algorithm,
position) tell a narrow contract or model from a wide one, and its dynamic forms (execution, timing,
value, identity) grade functional coupling. A team that thinks in either scale can keep it. Neither
asks how far apart the two sides are or how often they change, which is why rule 1 exists.

Coupling is not a defect to drive to zero. Components that share nothing do nothing together; the
connections are what make them a system. Every connection shares some knowledge, and three questions
decide whether it is sound: *what* knowledge crosses it, *how far* it travels, and *how often* its
source changes. Answered badly, a change in one place breaks another that no reader could have
foreseen; that is what complexity means here, and it lives mostly in the connections, not in the
components.
Answered well, a change stays where it started.

## When to use vs. neighbours

- Splitting or merging anything — two modules, two packages, two services, two systems → this skill.
- Deciding whether two components integrate through a contract or by sharing knowledge → this skill.
- Deciding how much design effort a component deserves, or why a "simple" area keeps breaking →
  this skill.
- Which architecture family a whole service belongs to — hexagonal or flat-layered →
  `architecture-choice`. It loads alongside this skill and costs its decision out using the volatility
  judgement below; this skill supplies that judgement but never picks the family.
- Which package a module belongs in *once the boundary is drawn*, and what it may import →
  `hex-architecture` (in the `pyhouse-hex` plugin) or `flat-layered` (in `pyhouse-flat`), whichever
  style the project uses.
- What the module is called → `naming`; how it is packaged, exported and imported — one class per
  module, `__all__`, `__init__.py`, relative vs absolute → `python-packaging`, which owns the mechanics
  of a boundary this skill has already decided to draw.
- Whether a specific dependency gets a `Protocol` → the architecture skill's own rule decides
  (`flat-layered`, in the `pyhouse-flat` plugin — no port before a second real implementation;
  hexagonal defines ports by default); this skill supplies the judgment that rule runs on.
- Reviewing a diff for knowledge that leaked across a boundary → this skill.

## The three dimensions

**Say which level is being designed before judging anything.** The same three questions apply to
functions inside a module, modules inside a service, services inside a workspace and systems inside an
organisation, and the answers change with the level. A class's public methods are a contract between
two of its callers and an internal detail to the service around it; two objects sharing one model
inside a module are model-coupled at their level and invisible one level up. Two readers who picture
different levels reach opposite verdicts on the same pair, so the level is named first.

### Shared knowledge — what one side must know of the other

Knowledge flows against the dependency: the side depended on exposes it, and the side that depends on
it must know it — both ways, where the knowledge is a rule the two carry together. The less the
dependent side must know, the less a change on the other side reaches it. Four kinds, strongest first:

| Kind | What the dependent side knows | How it shows |
|---|---|---|
| **intrusive** | internals never offered for integration — private tables, private objects, undocumented behaviour | reading another service's database; calling a module's `_private` helper |
| **functional** | a business rule, invariant or sequence the two sides carry together, so both change when it does | a flag that steers the other side's branch; two writes that must both happen; one validation written twice |
| **model** | the other side's model of its data — its entities and their fields, not its rules | two components importing one set of entity or table definitions |
| **contract** | an interface made for the integration, which hides the model behind it | a function signature, a message schema, an endpoint whose body is a type declared for it rather than the model's own |

Two points matter more than the names. **The stronger the kind, the less visible it is**: a contract is
written down where anyone can find it, while an intrusion can exist without the other side knowing.
And **strength is the chance a change crosses over, not the number of lines**: a two-line query on
someone else's table shares more than an interface of fifty methods.

**Knowledge written twice is functional coupling with no import to show for it.** Two components that
each carry the same rule — the same retry policy, the same test for "active", the same normalisation —
must change together or the system starts disagreeing with itself, whether or not either imports the
other. Imports are where coupling is easiest to see, not what it is.

### Distance — what a change on both sides costs

Distance is how far the shared knowledge travels, and so what it costs to change both ends at once: two
functions in one module are close, two packages in one service farther, two services farther still,
two systems the farthest. Their closest common package or module is a fair measure. Three things move
distance in ways the code layout does not show:

- **Ownership.** Code owned by two people or two teams is farther apart than the same layout owned by
  one; every change that crosses it needs both.
- **Runtime.** A synchronous call brings the two sides closer: one cannot work while the other is down,
  so their releases and failures are bound. A queue loosens that, but leaves the knowledge it carries
  as strong as before — a message that carries the sender's model is model coupling, and can be dearer
  to change than the call it replaced, because old and new formats must live side by side.
- **Lifecycle.** The other side of the trade. What sits close is built, tested and released together
  whether it is related or not, so distance is never free and never a goal: less of it makes changing
  both sides cheap and ties their releases; more of it frees the releases and makes every shared change
  dear. "Decoupling" is a change of price, not a direction.

Distance is **measured against the level being designed**: its farthest point is that level's own
boundary. Inside one service, two packages sharing deep knowledge are as unbalanced, at their level, as
two services doing it over a network. "It all runs in one process" excuses nothing.

### Volatility — how often the source changes

Strength says how likely a change is to cross; distance says what crossing costs. Volatility says how
often there is a change at all, and so whether a poor connection matters. A badly coupled component
nobody changes harms no one; the same component under steady change is where every release breaks.

Read it from the business domain, in domain-driven design's terms:

- **Core** — what the business competes on and keeps reshaping on purpose (pricing, matching,
  ranking). The most volatile, and where a boundary mistake costs the most.
- **Supporting** — needed, plain, with nothing to buy for it: back-office CRUD, internal ETL, glue.
  Rarely changes, and makes up most of most codebases.
- **Generic** — a problem solved elsewhere and bought or reused (authentication, mail delivery,
  commodity APIs). Its function rarely changes; its provider may — switched, run beside another,
  replaced. How narrow its contract should be follows from how real that switch is: an API with live
  competitors earns a narrow one, the main datastore or the identity provider may not. Name the switch
  and price it before deciding it will never come.

The commit log is evidence, not the measure. It reads high where a component churns with fixes, and low
where a core area has become too tangled for anyone to touch. The question to settle is whether the
business would change it if change were cheap.

## The balance rule

Strength and distance must **pull against each other** — one high, the other low:

| | close | far apart |
|---|---|---|
| **little shared** | local complexity — unrelated things kept together, so every change wades through them | **loose coupling** — balanced |
| **much shared** | **high cohesion** — balanced; changing both is cheap because they are close | global complexity — every change crosses a costly boundary; a distributed monolith |

Loose coupling and high cohesion are not two goals in tension; they are the two balanced corners of one
rule. Volatility then decides which imbalances are worth fixing:

```
modular  = strength XOR distance        (one high, one low)
balanced = modular OR NOT volatility    (or the source is not going to change)
```

This is a judgement, not a measurement: the levels are estimates, and they move with the level being
designed. An imbalance in a supporting or generic component is not a fault to apologise for — its low
volatility pays for it, and the effort spent tidying it is effort the core did not get. Put structure
where change is expected: in the core first, and in front of a generic dependency whose provider can
really be replaced.

## Applying it — the recurring decision shapes

### Split or merge?

The two unbalanced corners give both answers. Unrelated things kept together — little shared, close —
move apart: into their own functions, modules or packages, so a change to one stops wading through the
rest. Much shared across a far boundary — do **not** split further, which only
adds distance. Lower the strength by putting a contract on the boundary, or lower the distance by
bringing the two together, choosing by which kind of change is more likely.

### Contract or shared knowledge?

What crosses a far boundary crosses as a contract — explicit, named, owned.
Components integrate through the contract the boundary publishes — an endpoint, a message schema, a
function signature — and never through each other's internals. A client class turns its SDK's world
into the service's own types at the boundary, and `exception-catalog` does the same for errors.
A contract is worth the distance it spans: one put in front of a call inside the same module is
ceremony, and ceremony is how this rule gets a bad name.

### How much effort does this component deserve?

As much as its volatility asks, not as much as caution suggests. The core gets the full set — layers,
ports, contracts. A supporting workflow gets the flat shapes and keeps its shortcuts. A generic
dependency gets a narrow contract when switching its provider is a real prospect; this is the judgement
`flat-layered`'s "second real implementation" rule (in the `pyhouse-flat` plugin) runs on — a
commodity dependency with a named, credible alternative is where a port stops being speculative, and a
sticky one rarely gets there. Structure added anywhere else is a cost nobody pays back.

### Naming a boundary — encapsulated knowledge and change vectors

Before creating a module, a package or a workspace member, be able to write two things:

1. **What it hides** (its encapsulated knowledge) — what this component knows that no other may
   assume: the tables it owns, the upstream it talks to, the terms it defines. If nothing can be named,
   there is no boundary, only a category word — `naming`'s vague-noun failure at a larger size.
2. **What changes it** (its change vectors) — two or three likely changes that would touch *only* this
   component. A boundary belongs where change is expected to stop; if every likely change drags a
   neighbour along, it is in the wrong place and no interface will save it.

Both are two sentences in the change's description, not documents. They pay off when the component is
created: the cheapest test of a boundary, run before there is code to couple.

### Worked example — a library's public surface

A library's importers sit as far from it as anything can — other repositories, other release cycles —
so what they import is a contract: the names its root re-exports, versioned, and nothing else. Its own
modules sit close together and may share its model freely. The same balance decides a CLI's command
modules against the work they call, several services sharing one store, and two functions in one file.

## Rules

1. **Never judge a boundary on one dimension.** Strength, distance and volatility, every time. A
   review that counts imports has measured a shadow of one of them.
2. **Name the level of abstraction before classifying anything.** What counts as a contract, and
   what counts as far apart, are both properties of the level being designed, not of the code. An
   unstated level is how two readers reach opposite verdicts on the same pair of components.
3. **Never "just decouple".** Decomposition raises distance and buys lifecycle freedom you may not
   need. Every split or merge proposal states which imbalance it fixes and what price the new
   distance charges; one with no strength-and-distance reasoning behind it is fashion, not design.
4. **Judge volatility from the domain; the commit log is evidence, not the measure.** Churn from fixes
   reads as volatility and a core area too tangled to touch reads as stability; both are findings about
   the code, not inputs to drawing its boundaries.
5. **Effort follows volatility.** The depth of structure a component gets — ports, layers, contract
   discipline — is proportional to how likely the business is to change it, which is a property of
   the domain, not of the engineer's caution. Low volatility is a licence, not a debt: a pragmatic
   shortcut in a supporting or generic component is a decision with a reason, and polishing it is
   effort misallocated from the core.
6. **What crosses a high-distance boundary crosses as a contract.** Intrusive knowledge — tables,
   private objects, undocumented behaviour — across a service or ownership boundary is the worst
   square on the board, with nothing to neutralise it but luck. A contract that is inconvenient is
   fixed, or the distance lowered; it is never bypassed.
7. **Duplicated knowledge is coupling even with zero imports.** A rule implemented twice must
   change twice; that is functional coupling wearing camouflage, and grep will not find it for you.
   A business rule is owned once and shared, never written a second time, wherever its source can
   change; one whose source does not change may stand in two places under rule 5's licence.
8. **A boundary must have nameable encapsulated knowledge and survive its change vectors.** The
   two-sentence test at creation time: knowledge that cannot be written in one sentence is only a
   category word, and a boundary every plausible change crosses is drawn where change does not stop.
   On failure, merge or redraw — do not proceed and hope.
9. **Strength and distance counterbalance — one high, one low — wherever volatility is expected.**
   High knowledge shared at high distance — one service reading another's tables, two services
   mutating one shared model — is global complexity: lower the strength with a contract or lower the
   distance by co-locating, and do not split reflexively. Unrelated components kept close is local
   complexity: move them apart.

## Hard stops

- Asked which family a whole service belongs to — whether it gets ports and layers at all → stop, use
  `architecture-choice`; this skill supplies the volatility judgement and never picks the family.
- Asked which package a module goes in once the boundary is drawn, or what it may import → stop, use
  `hex-architecture` (in `pyhouse-hex`) or `flat-layered` (in `pyhouse-flat`), whichever the project
  uses, or the project's own layout where neither applies.
- Asked what a module is called, or how it is exported and imported → stop, use `naming` or
  `python-packaging`.
