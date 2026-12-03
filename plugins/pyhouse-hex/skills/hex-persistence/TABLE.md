# hex-persistence — the `Table`

Topic file of `hex-persistence`. The mechanism-free obligations are `persistence` rules 7 and 9–13
(the table-name derivation is `hex-conventions`' `pluralize`); what follows is the **SQLAlchemy Core +
Postgres** binding that satisfies them.

Column types are a design decision (`persistence` rule 10) — a JSON column, an array column, a check
constraint, a foreign key — which is why the column-type rules come first.

## Naming convention (load-bearing — do not deviate)

Defined once in `src/myapp/infrastructure/postgres/metadata.py`:

```python
from sqlalchemy import MetaData

__all__ = ["metadata"]

metadata = MetaData(
    naming_convention={
        "ix": "ix_%(column_0_label)s",
        "uq": "uq_%(table_name)s_%(column_0_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    }
)
```

The names it generates are exactly what the repository's translator (`REPOSITORY.md`) matches on:

- PK: `pk_foos`
- unique on `name`: `uq_foos_name`
- index on `created_at`: `ix_foos_created_at`
- an FK from an owned child, `foo_children.foo_id → foos.id`: `fk_foo_children_foo_id_foos`
- check with `name="name_non_empty"`: `ck_foos_name_non_empty`

**For a `CheckConstraint`, `name=` is the suffix** — the convention prepends `ck_<table>_`. Pick a
stable, descriptive suffix.

## Template — table file

In `src/myapp/infrastructure/postgres/tables/foos.py`:

```python
from sqlalchemy import CheckConstraint, Column, DateTime, Table, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from ..metadata import metadata

__all__ = ["foos_table"]

foos_table: Table = Table(
    "foos",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True),
    Column("name", Text, nullable=False, unique=True),
    Column("note", Text, nullable=True),
    Column("created_at", DateTime(timezone=True), nullable=False, server_default=func.now(), index=True),
    Column("updated_at", DateTime(timezone=True), nullable=False, server_default=func.now()),
    CheckConstraint("char_length(name) > 0", name="name_non_empty"),
)
```

`index=True` on a column is the single-column index with no `name=`: the convention names it
`ix_foos_created_at`, exactly what the revision writes out. `unique=True` on `name` exists only where the
aggregate has a natural key, and `name` is this template's: an aggregate identified by its id alone
drops it, and with it the translator's `uq_foos_name` branch and the conflict class that branch
returns. Where the list still filters or sorts on it, it keeps an index instead (`index=True`,
`ix_foos_name`, `persistence` rule 12), and the revision's `UniqueConstraint` becomes
`op.create_index`.

## Rules — column types

- **UUID:** `UUID(as_uuid=True)` from the dialect module. Never plain `UUID()`.
- **Timestamps:** `DateTime(timezone=True)` with `server_default=func.now()` for `created_at` /
  `updated_at`. Never naive.
- **Text:** `Text`, not `String(n)` (`persistence` rule 11).
- **Integers:** `Integer`; `SmallInteger` only when the domain is genuinely bounded.
- **Booleans:** `Boolean`.
- **Enums:** `Text` plus a `CheckConstraint` whose values are built from the domain enum, never typed
  out — `CheckConstraint(column("status").in_([s.value for s in FooStatus]), name="status_valid")`, with
  `column` from `sqlalchemy` — and never a database `ENUM` type (`persistence` rule 11).

## Rules — FK `ondelete`

- `RESTRICT` — the target is a **referenced lookup**.
- `CASCADE` — the target is the **parent of an owned child** (`foo_children.foo_id → foos.id`).
- `SET NULL` — only when the column is nullable and absence carries domain meaning. Rare.

Pick once, and document the consequence in the repository's `delete`.

## Rules — indexes

- What to index is `persistence` rule 12; an FK column's index is declared, because the library creates
  none for it.
- Single-column index name: `ix_<table>_<column>`. A composite index is named explicitly with the same
  prefix.
- **A bare string argument to `Index` is a COLUMN NAME, not an expression.**
  `Index("ix_foos_name_lower", "lower(name)")` makes the library look for a column literally named
  `lower(name)` and raise at `MetaData` construction — lint and type-check stay green, only constructing
  the table catches it. A **functional index** wraps the SQL:
  `Index("ix_foos_name_lower", text("lower(name)"))`.

## Rules — constraint names (load-bearing)

- **In the `Table`, pass no `name=` for a primary key, an FK, or a single-column unique or index** — the
  convention builds the right name out of the table and that one column.
- **A composite unique constraint carries an explicit `name=`.** The convention interpolates the
  **first** column only, so an auto-name silently drops the rest: `UniqueConstraint("foo_id", "position")`
  and `UniqueConstraint("foo_id", "kind")` on one table both come out `uq_<table>_foo_id` — two different
  constraints under a single name, and the translator left matching a name the database does not hold. A
  composite index is named explicitly for the same reason.
- **Always pass `name=` (the suffix) for a `CheckConstraint`** so the convention can prepend
  `ck_<table>_`. Writing the full name yields `ck_foos_ck_foos_name_non_empty`.
- **The same rules hold inside a revision's `op.create_table`.** `env.py` hands the shared metadata to
  the migration tool as `target_metadata`, so `op.create_table` builds on the convention exactly as the
  `Table` does.

## Rules — junction and owned-children tables

- **Junction table:** a composite primary key across both FKs and no surrogate `id`; both columns
  `primary_key=True`; index the non-leading FK column.
- **Owned-children table:** a surrogate `id`, an FK to the parent with `ondelete="CASCADE"`, and a unique
  constraint on the natural identity —
  `UniqueConstraint("foo_id", "position", name="uq_foo_children_foo_position")`.

## Rules — server vs application defaults

- `created_at` / `updated_at` use `server_default=func.now()`.
- Application-managed `updated_at` on update: the repository sets it with `func.now()` in the `UPDATE`
  (`persistence` rule 9).
- A domain-meaningful default uses `server_default="…"`, and the value stays **identical** between the
  table definition and the revision.

