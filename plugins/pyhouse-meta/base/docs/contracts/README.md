# Contracts

What one part relies on in another and could be broken by it: an API, a message, a table another part reads, a file
format, a shared library. Each contract is defined in its owner; this index says where. A change to a contract updates
its row as part of the same work.

| Contract | Owner | Consumers | Defined in | How a change is coordinated |
| --- | --- | --- | --- | --- |
