# flat-persistence — the repository class

Topic file of `flat-persistence`. The mechanism-free obligations are rules 1 and 7 in `SKILL.md`, and
`persistence` rules 1, 2, 4–8 and 15–17; what follows is the **SQLAlchemy async + asyncpg** binding
that satisfies them, and one paragraph on what `persistence` rule 21 comes to here for a
batched write.

The class that owns a write and builds its statements, the translator that turns the driver's error
into the service's own, the pure function that maps rows back into the service's declared types.

## The repository class — SQLAlchemy async (one declared transaction owner)

`src/myapp/postgres/foo_repository.py` — a concrete class, no `Protocol` (rule 1), named for the record
it stores plus `Repository` (`naming`). **Every public method opens and owns its transaction**, which is
this class's declared half of `persistence` rule 1, and it builds the statements it runs.

```python
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.exc import DBAPIError
from sqlalchemy.exc import TimeoutError as PoolTimeoutError
from sqlalchemy.ext.asyncio import AsyncEngine

from myapp.schemas import Foo

from ..exceptions import MyappError, StorageUnavailableError, StorageWriteRejectedError
from .foo_table import foo_table

__all__ = ["FooRepository"]

_DRIVER_ERRORS = (DBAPIError, OSError, PoolTimeoutError)
_REFUSED_DATA_CLASSES = frozenset({"22", "23"})


class FooRepository:
    def __init__(self, engine: AsyncEngine) -> None:
        self._engine = engine

    async def upsert(self, foo: Foo) -> None:
        statement = insert(foo_table).values(external_id=foo.external_id, name=foo.name)
        try:
            async with self._engine.begin() as connection:
                await connection.execute(
                    statement.on_conflict_do_update(
                        index_elements=[foo_table.c.external_id],
                        set_={"name": statement.excluded.name},
                    )
                )
        except _DRIVER_ERRORS as exc:
            raise _translate(exc) from exc


def _translate(exc: DBAPIError | OSError | PoolTimeoutError) -> MyappError:
    original_error = exc.orig if isinstance(exc, DBAPIError) else None
    driver_error = original_error.__cause__ if original_error is not None else None
    sqlstate = getattr(driver_error, "sqlstate", None)
    if sqlstate is not None and sqlstate[:2] in _REFUSED_DATA_CLASSES:
        return StorageWriteRejectedError(
            "the datastore rejected the write",
            {"sqlstate": sqlstate, "constraint": getattr(driver_error, "constraint_name", None)},
        )
    return StorageUnavailableError(
        "the datastore could not complete the operation",
        {"sqlstate": sqlstate},
    )
```

The class takes its engine as a **constructor argument**, never reaching for the factory itself, so a
test can point it at a container without touching the environment.

The conflict clause is derived from the statement's own `excluded` row, so the update set names the
incoming values of the row that conflicted (`persistence` rule 15). The set is declared here, per
write, and never holds the key matched on; a write with nothing to update on conflict says
`on_conflict_do_nothing()` instead, because a `DO UPDATE` with an empty `SET` is a syntax error. Where
writes for one key can arrive out of order, the record carries its ordering stamp and the clause gains
a `where=` keeping the stored row unless the incoming stamp is newer (`persistence` rule 16).

`upsert` is `persistence` rule 17's worked case: a foo already recorded is resolved by the statement's
own conflict clause, never by asking whether its external id exists before writing.

**A method that takes a batch** is written to `persistence` rule 21 against asyncpg's cap of 32,767
bind parameters per statement, divided by `len(foo_table.columns)` — the table's width, since the
client-side key default binds a value per row too — and collapses inputs sharing an external id before
each statement (`persistence` rule 17), because Postgres refuses an `ON CONFLICT DO UPDATE` that touches one row twice
(SQLSTATE `21000`) and the translator would report that as the store being unavailable.

**Where one write spans statements** — a parent and its children, a later statement that needs keys an
earlier one resolved — every statement sits inside this one `engine.begin()` (`persistence` rule 2),
and keys a statement resolved come back from that statement's own `.returning(...)`, never from a
second read. Under an empty update set
`DO NOTHING` returns no row for the conflict it skipped, so a write whose keys are read back declares a
non-empty one.

**The whole engine block sits inside the `try`, in every public method, a read as much as a write**
(`persistence` rule 4). Three types reach the `except`: SQLAlchemy wraps what the driver raises in its
own `DBAPIError`, except a refused connection, which asyncpg reports as the socket's `OSError` and
SQLAlchemy lets through unwrapped, and a pool with no connection free within its timeout raises
SQLAlchemy's own `TimeoutError`, which is neither — which is why `_DRIVER_ERRORS` names all three.

`_translate` **ends by returning a catalogue exception**: the last statement is the fallback, not a
re-raise of the driver's type. Without it every caller's `except` clause ends up written against a
library it was supposed never to import. A refusal of the data — an SQLSTATE in the data-exception or
integrity-violation class — becomes `StorageWriteRejectedError`; everything else, a failed read and a
failed connection among them, becomes `StorageUnavailableError`, a name that holds for a read as well as
a write. It matches on the SQLSTATE and the constraint name the driver reports — never on the error's
text, and never on SQLAlchemy's subclass, which its asyncpg adapter assigns to only some SQLSTATEs — and
puts them, not the stringified error, into `context`. SQLAlchemy wraps the asyncpg exception in an
adapter, and the adapter chains asyncpg's own exception as its `__cause__`, so both are read off that.
The classes are the service's own, declared in its one catalogue: `StorageWriteRejectedError` is a
bare subclass of the root `MyappError`, and so is `StorageUnavailableError` (`exception-catalog`). **Where a caller
acts on one particular constraint, that constraint gets a branch of its own ahead of the SQLSTATE-class
check, matched on the full generated constraint name (`persistence` rule 7)** and returning the class
the caller catches, with the offending field and that name in its `context` (`persistence` rule 6).

**A second repository class shares the store's translation** (`persistence` rule 5): the tuple, the
SQLSTATE classes and the final two returns move into `errors.py`, exposing a public translator each
class calls after checking its own constraints.

Where the class reads, every read maps its rows through one **pure function** (`_row_to_foo`,
`persistence` rule 8), so one unit test pins it and nothing above this package sees a column name.
