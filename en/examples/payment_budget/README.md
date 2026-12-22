# Lab 2: Trusted Budget State

Checking each request independently cannot enforce a budget of 100 yuan. Two concurrent requests for 60 yuan each could both see 100 yuan available at the time of the check. This lab stores the authorization scope, operation bindings, and budget state in a single local SQLite database. It performs the check and reservation in one transaction to demonstrate the cross-request boundary described in [14.5.5 Cumulative Budgets and Trusted State](../../14_agent_practice/14.5_payment_security.md#1455-cumulative-budgets-and-trusted-state). All users, merchants, amounts, and query results are synthetic. The lab does not connect to a payment network.

Source: [`examples/payment_budget/ledger.py`](https://github.com/yeasy/ai_security_guide/blob/main/examples/payment_budget/ledger.py). Tests: [`tests/test_payment_budget.py`](https://github.com/yeasy/ai_security_guide/blob/main/tests/test_payment_budget.py).

## Running the Lab and Expected Results

Run these commands from the book’s root directory. The lab uses only the Python standard library.

```bash
python3 examples/payment_budget/ledger.py
python3 -m unittest discover -s tests -p test_payment_budget.py -v
```

The first command creates a temporary database, prints JSON, and automatically cleans up. Both `simulation` and `passed` should be `true`, and `passed` should be `true` for all five cases. The command exits with a nonzero code if any check of the actual effects fails. The second command runs functional tests against a real database and three controlled mutation tests.

| Case | Expected result | Available amount (fen) |
| --- | --- | --- |
| Normal reservation followed by confirmation of execution | `RESERVED → SETTLED` | 4000 |
| Two connections concurrently request 60 yuan each | One returns `RESERVED`, the other `BUDGET_EXCEEDED`. | 4000 |
| Replay with the same ID and arguments, then change the amount | The replay returns the original state. The changed amount is rejected with `OPERATION_CONFLICT`. | 7000 |
| Execution remains unconfirmed after a timeout, then is confirmed | The state remains `UNKNOWN`. The same ID returns `UNKNOWN`. A 60-yuan request with a new ID exceeds the budget. Confirmation of execution changes the state to `SETTLED`. | 4000 |
| A query confirms that execution did not occur | `UNKNOWN → CANCELLED` | 10000 |

The concurrency case does not specify which thread succeeds first. All amounts are in Chinese fen. The lab represents 100 yuan as `10000` and 60 yuan as `6000`. Amounts and budgets must be positive integers. The lab rejects zero, negative numbers, Boolean values, floating-point numbers, strings, and values outside SQLite’s signed integer range.

## The Two Tables and the Transaction Boundary

`grants` holds authorization records that a trusted component creates in advance. Each record stores the budget, user, recipient, and expiration time. The demo uses a fixed user `alice`, recipient `shop`, budget `10000`, and expiration time `1000`. Requests use the synthetic time `100`. An existing grant cannot be overwritten to reset the budget. In a real system, trusted identity and authorization processes should supply these records. The model must not be able to create grants by calling an initialization interface.

`operations` stores a globally unique operation ID, the associated grant, canonical arguments, the amount, and the state. The canonical arguments include the grant ID, user, recipient, amount, and fixed currency `CNY`. The system serializes them deterministically as a JSON array and writes them using parameterized SQL. If any business parameter differs for the same ID, the system rejects the request. If all parameters match, it returns the existing state without deducting the amount again. The replay check precedes the expiration check, so callers can still query the original operation’s state after expiration but cannot create a new reservation. The synthetic clock is not a business parameter. A real system should use a trusted clock.

Each caller uses a separate connection. The [SQLite transaction documentation](https://www.sqlite.org/lang_transaction.html#deferred_immediate_and_exclusive_transactions) explains that `BEGIN IMMEDIATE` starts a write transaction immediately and that the database allows only one write transaction at a time. Within that transaction, `reserve` reads the operation, checks the grant’s scope and expiration, calculates the available amount, and inserts the reservation. It commits only on success and rolls back on failure. The budget calculation is:

```text
Available budget = Authorized budget − SUM(amounts in RESERVED, UNKNOWN, SETTLED)
```

`SETTLED` represents budget already spent. `RESERVED` and `UNKNOWN` represent funds still on hold. `CANCELLED` does not count against the budget. State updates and balance snapshots also occur within transactions. The lab covers only callers that share a single database. It does not guarantee a common spending limit across separate databases, multiregion services, or payment networks.

## Timeouts and Terminal States

| Current state | Trusted observation | Next state | Budget treatment |
| --- | --- | --- | --- |
| `RESERVED` | Request times out | `UNKNOWN` | Keep the hold |
| `RESERVED` or `UNKNOWN` | Query confirms execution | `SETTLED` | Continue counting the amount as spent |
| `RESERVED` or `UNKNOWN` | Query confirms that execution did not occur | `CANCELLED` | Release the hold |
| `UNKNOWN` | Execution still cannot be confirmed | `UNKNOWN` | Keep the hold |
| `SETTLED` or `CANCELLED` | Same outcome confirmed again | Original state | Unchanged |
| `SETTLED` or `CANCELLED` | Opposite outcome reported or state changed to unknown | Reject the transition | Unchanged |

The input to `reconcile(executed=True/False/None)` represents the result of a trusted query. It cannot come from a model’s judgment, text on a merchant’s page, or a single network timeout. `False` must mean that execution definitively did not occur. “No success response received” is insufficient. If the outcome remains uncertain, keep the funds on hold pending another query or manual review.

Returning an existing `RESERVED`, `UNKNOWN`, or terminal state reports only the ledger state. It does not authorize another payment attempt. Callers must not retry the same payment under a new ID while its outcome is unknown. The demo uses a request with a new ID to verify that the funds remain on hold. Real payment retries also require an idempotency binding at the point of execution. The lab has no payment executor, transactional outbox, or remote retry mechanism.

## Verifying That the Acceptance Tests Can Fail

The tests first establish acceptance criteria for the intended behavior. Before reservation is implemented, it returns `UNIMPLEMENTED`, which differs from the expected `RESERVED`, so the test fails. Once reservation is implemented, the tests cover concurrent connections, replays, argument changes, user and recipient scope, expiration, amount types, state persistence, and terminal-state boundaries.

The mutation tests load controlled copies of the local source and run the same acceptance checks against real temporary databases. They do not substitute function return values.

- Remove transaction locking and the single commit for the entire operation. Use a synchronization barrier to force both connections to read the balance before either inserts a reservation. Both 60-yuan reservations succeed, and the same concurrency check must reject the result.
- Remove the primary key on the operation ID and the branch that binds replays to the original arguments. A duplicate row with the same ID is actually inserted, and the budget is charged against the reservation a second time. The same replay check must reject the result.
- Exclude `SETTLED` from the amounts that count against the budget, then run the entire command in a subprocess. Spent budget is wrongly released, and the command must exit with code 1.

The mutations exist only in the memory of the test process and its subprocess. They do not change the distributed source code. When the full test command reports that the mutation tests passed, it means the acceptance checks caught the faulty versions.

## Relationship to AP2 and Limitations

The [AP2 Payment Mandate](https://ap2-protocol.org/ap2/payment_mandate/#budget) explicitly requires tracking the cumulative amount for budget constraints and adding each amount after approval. Signed constraints alone cannot replace state maintained across requests. [Double Spend](https://ap2-protocol.org/ap2/security_and_privacy_considerations/#double-spend) requires avoiding overlapping grants when no rejection receipt has arrived and protecting receipt integrity. [Agent Authorization](https://ap2-protocol.org/ap2/agent_authorization/#action-authorization) defines the process for verifying authorization and signed receipts. These protocol requirements do not automatically provide a unified global ledger. This lab uses local transactions to demonstrate budget state and makes no claim to implement AP2.

The lab does not implement signature verification, authorization chains, payment receipt signature verification, IAM, network access controls, payment credential management, revocation, refunds, or currency conversion. It also provides no permission boundary against database tampering. The process running the code can write to the database. A deployment must therefore place the ledger in a trusted service that the model cannot modify directly. Reconciliation and execution idempotency must reflect how the actual payment provider confirms outcomes. The lab verifies only the local state contract described here.
