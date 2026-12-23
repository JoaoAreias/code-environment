# Specify 3: Scenarios and Boundaries

The criteria are written. First run this, with the code files the behavior runs through; it prints the code's Waiting points, the places where it waits for something else:

```bash
python3 {{SPEC_DRIVEN_DIR}}/scripts/phase_start.py boundaries <feature> --paths <files>
```

Then write the Scenarios, and look for the boundaries of each criterion.

## 1. Scenarios: the test contract

Every criterion has at least one Gherkin Scenario. Scenarios, not tests, are the contract: each test written later proves exactly one Scenario and copies its ID and text.

````markdown
1. **PAY-01**: IF the card is expired THEN the system SHALL decline the payment with error `card_expired`.

   ```gherkin
   Scenario: PAY-01.S1 expired card
     Given a card that expired last month
     When the customer pays 10.00
     Then the payment is declined with "card_expired"
     And no charge is created
   ```

   **Proof**: test
````

- Scenario IDs are the criterion's ID with `.S1`, `.S2`, and so on.
- Every clause of a criterion gets a Then step in some Scenario. A criterion that says "declines the payment and creates no charge" needs both outcomes asserted.
- Say what happens in the glossary's terms ("the Order is cancelled and its Invoice with it"), with concrete values and one observable outcome, reached through the public interface of the module that holds the rule. Only the Scenario of a contract criterion names a status code, a route or a wire shape. A Scenario that says how ("calls the gateway client") is a future Implementation-Coupled Test; rewrite it as what happens.
- A Given names a state the system can actually be in and that the interface can build, and only the facts the outcome depends on. An expected value comes from the code or from the user, never from memory.
- Risks follow the record. A risk the record says to handle has a Scenario that covers its failure mode. A risk the record accepts gets none. An applicable risk the record does not address is a grill question, not a Scenario.
- The `**Proof**:` line after the fence is `test` (the default, assumed when the line is absent) when a Behavior Test proves it, or `inspect` when no test can exercise it (a prompt, infrastructure code, configuration) and the Verifier proves it by reading the final files. Never mark a Scenario `inspect` to avoid a test that could be written. `retired` marks a Scenario a later feature withdrew.
- A property-based test may prove a Scenario whose Given ranges over many inputs, with a fixed seed and the project's own property-testing library.

## 2. Boundaries

A Scenario exists to show where the behavior could break. For each criterion, go through these seven kinds and ask of each: is there a case of this kind here?

1. **Nothing, one, many**: an empty input, an empty collection, exactly one, several.
2. **Limits**: a length, a count or a range that the criterion or the code names: at the limit, just under it, just over it.
3. **Kinds**: each kind of the thing that the glossary or the code tells apart.
4. **Text as people type it**: letter case, accents, leading and trailing spaces, characters with a special meaning.
5. **Order and repetition**: the same action twice; the action on a thing that is already gone; two actions the other way round.
6. **Afterwards**: what the things the action touched look like after it, and the things it must not touch. For a criterion about a failure: a Scenario in which the user's next ordinary action, after the failure, works as it did before.
7. **Meanwhile**: the action while another is under way. Take each Waiting point the command printed, and write one row for it in a table under `### Spec writing` in the record:

   ```markdown
   **Meanwhile pass**

   | Waiting point | Can the action overlap it? | What the user sees when it finishes afterwards | Scenario or question |
   | --- | --- | --- | --- |
   | `orders.js:40` the payment call | yes: cancel while it runs | the cancelled Order shows as paid | Q7 |
   ```

   `meanwhile: none` is allowed only when no row says yes.

Read the code the behavior will run through for the limits and the kinds it really has: a text cut at 40 characters is a limit, and two kinds of Message are two kinds.

For each case you find:

- **The criteria already decide its outcome**: write its Scenario. No question.
- **They do not, and it bears on the purpose or is hard to reverse**: ask the user, one question per turn.
- **They do not, and it is neither**: settle it by the simplest rule, write its Scenario, and keep it for the list of defaults you show with the spec.
- **It is of the kind "meanwhile"**: always ask it as a risk, one question per criterion that lists its cases, with two options: "handle it", with the simplest handling, or "accept the risk". Never write that Scenario unasked.

Append each question with its answer, and each default, to the Grilling Record's Session path under `### Spec writing`, with the Decision it settles. A default is `Decided by: agent`.

After the Scenarios of each criterion, write one line that gives every kind a Scenario ID, a question or `none`:

```markdown
**Boundaries**: nothing, one, many: PAY-01.S2; limits: none; kinds: PAY-01.S3; text: none; order and repetition: Q7; afterwards: PAY-01.S1; meanwhile: none
```

`none` means you looked and the criterion has no case of that kind. Do not write a Scenario that only repeats the criterion on its plainest input when another Scenario already does.

Next: [`specify-4-gate.md`](specify-4-gate.md)
