# Gas in simple words

Every write to the blockchain is executed and stored by every node, so it costs gas (paid by the sender).
Reading with a view function from outside the chain is answered by one node from its copy of the data, and does
not change anything, so it costs no gas.

Storage writes (SSTORE) are among the most expensive operations, and longer strings cost more to store.

| Function | Type | Gas (transaction cost) | Why |
|---|---|---|---|
| deployment | write | | |
| post("Hello") | write | | |
| post("a much longer message ...") | write | | |
| count() | view | 0 when called directly | |
| getEntry(0) | view | 0 when called directly | |

Note: a view function costs gas when ANOTHER contract calls it inside a transaction.
