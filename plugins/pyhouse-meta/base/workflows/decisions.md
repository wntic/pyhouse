# Decision records

A decision that changes a contract between parts, or needs changes in more than one, is a record in `docs/adr/`. It says
what was decided, why, what else was weighed and what it costs. A decision about one part is recorded where that part keeps
its decisions (`docs` in `parts.toml`); where it keeps none yet, in its own `docs/adr/`, in this form.

## The form

`docs/adr/NNNN-<decision>.md`, with the next free number, counting records on branches not yet landed:

```
# ADR-NNNN: <the decision, as a sentence>

Status: proposed, YYYY-MM-DD.

## Context

The problem, and the facts about today's system the decision rests on, each with where it was checked.

## Options considered

- **<An option>**: why not.

## Decision

Numbered statements a part can act on.

## Order                                   (where the steps depend on each other)

1. **<part>**: what it does, and what it waits for.

## Consequences

What gets easier, what gets harder, what it costs, which contracts change.

## Not now                                 (what was left out on purpose)

## Open points                             (only while proposed)
```

It holds no progress and no design work: branches, releases, measurements and drafts are the epic's, and what the
decision rests on is summed up in Context. One that grows long is usually several decisions.

## Status

| Status | Meaning |
| --- | --- |
| `proposed, <date>` | under discussion; anything in it may change |
| `accepted, <date>, by <name>` | the decision stands, and the parts act on it |
| `rejected, <date>, by <name>` | turned down, and kept for why |
| `superseded by ADR-NNNN` | a later record replaced the whole decision |

A record that replaces some statements of another leaves the rest standing: the earlier one's Status ends «; §N amended
by ADR-NNNN», and the later record's own ends «; supersedes ADR-NNNN» or «; amends ADR-NNNN §N», so each names the
other. While the later one is only proposed it says so alone, and the earlier one is marked when it is accepted.

**An agent never sets `accepted` or `rejected` by itself**: it records a person's word, with their name and the date.

## Accepting one

It is ready for that person when:

- every claim about today's system was checked, and says where;
- someone who did not write it read it for what it contradicts and for what goes wrong if it is done exactly as written,
  and each finding is answered in the text;
- no open point is left that the decision depends on.

## Changing an accepted one

If any part would have to do something other than what the record told it, that is a new record, and the old one changes
only its Status. Otherwise, a wording, a link or a clarification of what the decision already implies, it is edited in
place.

`docs/adr/README.md` is generated: run `scripts/workspace.py index` in the change that adds a record or changes a Status.
