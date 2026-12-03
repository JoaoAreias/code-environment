# When to Mock

Every test proves the behaviour one Scenario names. That behaviour is usually in the Core, and it may be periphery code, such as downloading rates from an outside API, when the grill gave that code a Scenario. Periphery code that no Scenario names gets no test of its own. The Scenario draws the line of what is under test.

- Everything the Scenario's behaviour includes runs for real. When the Scenario describes a flow across several pieces of functionality, all of them run for real. When the behaviour includes a database query, the test runs the real repository against a local stand-in database (in-memory SQLite, PGLite or similar), so the real query runs and only the database server is replaced. When it does not, the repository lies outside the line and is faked.
- Everything outside it is replaced by a simple fake. What the thing is decides how the fake gets in:
  - **Collaborators** are objects the project or a third party provides with behaviour of their own: repositories and databases, gateways and HTTP clients, and other core functionality the Scenario is not about, such as `MakePayment`. They are passed in as typed dependencies. A collaborator the project owns, or a third-party client whose library ships no test double, is faked through a small structural `Protocol`. A third-party client whose library ships its own test double, such as `httpx.MockTransport`, is passed in real and configured with that double; no `Protocol` or fake class is written for it. Only periphery code holds a third-party client. A core module never takes one: it reaches the outside system through a small structural `Protocol` that its tests fake (`../spec-driven/references/design.md`, step 5), and the peripheral adapter that implements that `Protocol` takes the real client.
  - **Runtime facilities** are part of the language itself: the clock, sleeping, randomness and environment variables. The code reads them directly, for example `datetime.now()`, and the test mocks them with the test framework, for example `unittest.mock.patch` or `freezegun`. They are never parameters and need no `Protocol`.

Example: `GenerateInvoices` reads contracts through a `ContractRepository` and charges each invoice through `MakePayment`, which is also core functionality. A Scenario says that generating invoices creates one invoice per active contract. Its test runs the real `GenerateInvoices` with a fake `ContractRepository` and a fake `MakePayment`, so nobody is paid. Another Scenario says that generating invoices charges each one. Its behaviour includes the payment, so its test runs `GenerateInvoices` and `MakePayment` for real and fakes only the database and the payment gateway. A third Scenario says that a cancelled contract is not invoiced, and the SQL inside `ContractRepository` decides which contracts are active. Its behaviour includes that query, so its test runs the real `ContractRepository` against a local stand-in database.

## Dependencies are typed parameters

A function receives each dependency it really uses as a typed parameter: a repository, an HTTP client, a payment gateway, other core functionality. It never builds that dependency inside itself. The parameter is what lets a test hand in a fake, or a client on its library's test double, for a dependency outside the Scenario's line.

```python
# GOOD: the function receives the dependencies it uses
def generate_invoices(contracts: ContractRepository, payments: MakePayment) -> list[Invoice]:
    ...

# BAD: the function builds its own repository, so a test cannot replace it
def generate_invoices(payments: MakePayment) -> list[Invoice]:
    contracts = SqlContractRepository(os.environ["DATABASE_URL"])
    ...
```

A function never takes a parameter that exists only for tests, such as `sleep=`, `clock=`, `transport=` or `now=`. Such a parameter is a test hook, not a dependency, and the test that uses it usually ends up checking the hook:

```python
# BAD: test hooks; the test asserts sleeps == [1, 2], which only checks the fake
async def download_rates(url: str, *, transport=None, sleep=asyncio.sleep) -> pd.DataFrame:
    ...

# GOOD: the function receives the client it uses
async def download_rates(client: httpx.AsyncClient, url: str) -> pd.DataFrame:
    ...
```

`download_rates` is periphery: it holds the client. The test for the good version builds a real `httpx.AsyncClient` on an `httpx.MockTransport` that returns a recorded response, and asserts a value in the returned frame. `httpx` ships `MockTransport` as its own test double, so no `Protocol` or fake client is written. When behaviour depends on the time, a sleep, randomness or an environment variable, the code reads it directly and the test patches it with the test framework instead of adding a parameter.

## Fakes are typed by a structural Protocol

A faked dependency is typed by a small structural `Protocol` that lists only the methods the caller uses. Such fakes are for collaborators the project owns, such as `ContractRepository` and `MakePayment`, and for third-party clients whose library ships no test double. The real class and the fake both satisfy it without inheriting from it, so the type checker accepts both. Design allows such a `Protocol` in exactly two cases: toward an outside system or volatile periphery, and for a dependency a Scenario's test must fake (`../spec-driven/references/design.md`, step 5).

```python
class ContractRepository(Protocol):
    def active_contracts(self) -> list[Contract]: ...

class MakePayment(Protocol):
    def charge(self, invoice: Invoice) -> Payment: ...


class FakeContracts:
    def __init__(self, contracts: list[Contract]) -> None:
        self._contracts = contracts

    def active_contracts(self) -> list[Contract]:
        return self._contracts


class NoPayment:
    def charge(self, invoice: Invoice) -> Payment:
        return Payment(invoice_id=invoice.id, status="paid")


def test_one_invoice_per_active_contract():
    """
    Scenario: INV-01.S1
      Given two active contracts, c1 and c2
      When invoices are generated
      Then there is one invoice for c1 and one for c2
    """
    contracts = FakeContracts([Contract(id="c1", amount_cents=1000), Contract(id="c2", amount_cents=2500)])

    invoices = generate_invoices(contracts, NoPayment())

    assert [invoice.contract_id for invoice in invoices] == ["c1", "c2"]
```

A fake is simple: it returns fixed data or keeps what it was sent. It has no logic of its own worth testing.

## What a test asserts

- The test asserts what the functionality produces: the value it returns, or the resulting state as the public interface shows it.
- It asserts what a fake received only when that is the behaviour: a message sent outside the system, such as a charge sent to the payment gateway or an email sent. In the charging Scenario above, the test runs the real `MakePayment` and asserts the charges the fake gateway received, because sending them is the behaviour.
- A test never asserts only a configuration value, and a test never exists only to call a mock. Coverage is wanted, but only from tests that run real functionality.
