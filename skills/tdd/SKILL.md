---
name: tdd
description: The test-first loop that spec-driven Execute runs for each Task, one Scenario at a time (red, then green). Use when spec-driven Execute works a Task, or when the user mentions "red-green-refactor" or asks what makes a good test. It does not build a feature or fix a bug on its own; that work starts in spec-driven.
---

# Test-Driven Development

This is the test-first loop spec-driven's Execute runs for every `test` Scenario of a Task: write that Scenario's test, see it fail, then write the code that makes it pass.

It never builds on its own. A feature or a bug fix starts in spec-driven: Specify writes the Scenarios, the user runs `/spec-review` and gives Execution Approval, and only then does Execute run this loop. Asked to "build X test-first" with no approved Task, start nothing here: say that the work goes through spec-driven and start its Specify phase.

## Once per Task, before its first test

- **The words.** Read `CONTEXT.md` when it exists, so test names and interfaces use the project's terms.
- **The Decisions.** The phase-start block Execute printed lists the Decisions that bind the code. A test follows them like the code does. When a Task cannot be done without contradicting an active Decision, stop and name it to the user.
- **The seams.** Test only through the interfaces the Task's Scenarios and `design.md` name; the user approved both, so do not ask again. When neither names the interface a Scenario is observed through, ask the user one question ("I would test this through `X`. Is that the right interface?") and wait. When the shape of the interface itself is in question, load the `codebase-design` skill by name for its vocabulary.

## The loop, for one Scenario

1. **Red.** Write the Scenario's test. Run it and see it fail for the reason the Scenario describes. Report the command and the failure before you edit any production file. A test that passes before the code exists proves nothing: fix the test; or, when an earlier cycle's code already covers it, say so and go on; or, when the behavior was there before the Task, tell the user. Never write the tests of several Scenarios in one step.
2. **Green.** Write only the code that makes this test pass. Run it again and report the passing run.
3. **Refactor**, with the test green, only the code this cycle wrote. Wider restructuring is not part of the Task: tell the user about it.

Then take the next `test` Scenario. One Scenario per cycle, never all the tests first: tests written ahead of the code check imagined behavior. An `inspect` Scenario gets no cycle; the Verifier reads it after the last Task.

## The test rule

**What a test is.** Each test proves exactly one Scenario. Its docstring, or the comment above it, carries the Scenario's ID and its Given/When/Then text, copied word for word from `spec.md`:

```python
def test_rejects_expired_card():
    """
    Scenario: PAY-01.S2
      Given a card that expired last month
      When the customer pays
      Then the payment is declined with "card_expired"
    """
```

**What it runs.** Everything the Scenario's behavior includes runs for real, in the core or in the periphery code a Scenario names. When that behavior includes a database query, the real repository runs against a local stand-in database such as in-memory SQLite. Everything outside the behavior is a simple fake. When a test needs a fake, open [fakes](triggers/fakes.md).

**How it reaches the code.** Through the public interface of the module that holds the business rule, for everything: it builds its Given, resets state and asserts through that interface. A test or a fixture never names a private part of production code (a private variable, a private function, a table read behind the interface), and never sets a field on an object the code returned. A Given the interface cannot produce is a wrong Scenario: stop and ask.

**Nothing in production code exists for tests.** No `reset()`, no test-only parameter, flag or hook. A test starts from a fresh object; when it cannot, the design is wrong: stop and say so.

**It makes its When happen.** When the Scenario says an answer arrives, a call fails or a Message is published, the test makes exactly that happen. A test that reaches its Then by another path proves another Scenario.

**A fake holds no rule.** It answers what the test tells it to. A Scenario whose rule lives behind a fake is proven where the rule lives: against a fake that imitates the rule, the test proves the fake.

**One test, one Scenario.** A status code or a wire shape that another system depends on is asserted by the test of a Scenario that names it, never added to another Scenario's test.

**What it asserts.** The outcome the Scenario's Then names: the value returned, or the resulting state. It asserts what a fake received only when the behavior is a message sent outside the system, such as a charge sent to a payment gateway or an email sent. No test only asserts a configuration value or a shape the code merely declares, and no test exists only to call a mock.

```python
# BAD: clears private state, and asserts that a fake was called although nothing leaves the system
def test_generates_one_invoice_per_active_contract():
    invoicing._invoices.clear()
    repo = Mock()
    repo.active_contracts.return_value = [contract_a]
    generate_invoices(repo)
    repo.active_contracts.assert_called_once()

# GOOD: the same Scenario through the public interface; the repository lies outside the behaviour, so it is a simple fake
def test_generates_one_invoice_per_active_contract():
    repo = FakeContractRepository(active=[contract_a, contract_b])
    invoices = generate_invoices(repo)
    assert [invoice.contract_id for invoice in invoices] == ["a", "b"]
```

**Where the expected values come from.** From the Scenario: a known literal, a worked example. Never recompute the expected value the way the code does (`assert add(a, b) == a + b`); such a **tautological** test passes by construction. A Then with no precise outcome is a spec-precision gap: say so, and never pass a vague assertion silently.

**Property-based tests** may prove a Scenario whose Given ranges over many inputs. Each runs with a fixed seed, carries the Scenario's text, and uses the property-testing library the project already has; a project without one uses example tests.

**Two checks on every test.** Would it still pass under a plausible wrong implementation? Then it is shallow: strengthen it. Would it fail under a refactor that changes no behavior? Then it is an **Implementation-Coupled Test**: it fakes the behavior the Scenario names, calls private code, checks through a side door such as a raw database query, or asserts calls when no message leaves the system. Rewrite it. When a test is flagged this way, or the user asks what makes a good test, open [test examples](triggers/test-examples.md).

## A test that proves a Scenario stands

- Never weaken it, make it less specific, or rewrite it afterward to make the code pass.
- Never delete it or skip it, and never use the test framework's skip, disable or pending mechanism to get past a failure.
- When one looks wrong, the Scenario is the question: stop and ask the user before you change either.

Next: return to `execute-2-task.md` of spec-driven and go on with the step after "Tests first".
