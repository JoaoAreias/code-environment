# Review Report Format

Both reviewers write one new file per run, at the path the Review context names. A Finding must stand on its own: someone who reads it weeks later, without you, can check it and decide. There is no overall verdict; the user's Dispositions are the verdict.

````markdown
# Spec Review SR2 · <feature>            <!-- or: # Change Review CR1 · <feature or branch> -->

- **Reviewed**: commit `abc1234`          <!-- Change Review: `base...head` -->
- **Inputs read**: spec.md, design.md, tasks.md, `.specs/decisions/csv-export.md` (D-csv-export.1 to .9), `.specs/decisions/money.md` (D-money.1), spec-review-1.md    <!-- every Grilling Record and legacy decision source you read -->
- **Outside sources**: `docs/rfcs/0007-ledger.md`    <!-- planning material from other flows that bears on this review; or: none -->
- **Evidence**: graph refreshed 2026-10-09 14:02 · `validate_spec.py` exit 0 · `validate_tasks.py` exit 0
  <!-- Change Review: graph · Sonar: analysis <date> of `<project>` (current), or "Sonar: missing by the user's choice" · Scenario check: <n> errors -->

## What this plan proposes

<two to five sentences, in your own words: what the plan adds and why>

## How the existing system works, according to this plan

<two to five sentences, in your own words: how the system works where the plan lands>

<!-- Change Review: one section in their place, "## What this Change does", of the same length.
     Write from what you read; never copy the plan's summary or the commit messages. -->

## Dimensions

| Dimension | Status | Findings |
| --- | --- | --- |
| Functional Correctness | not assessable (nothing built yet) | 0 |
| Practical Judgment | assessed | 0 |
| Thought Partnership | assessed | 0 |
| Verification | assessed | 1 |
| Engineering Craft | assessed | 0 |
| Truthful Reporting | assessed | 0 |
| Communication | assessed | 0 |
| Production Risk | assessed | 1 |
| Simplicity | assessed | 0 |

<!-- Status is one of: assessed · not assessable (<why>) · unverified (<why>) -->

## Lens checks

| Lens | What I compared | Result |
| --- | --- | --- |
| Domain | the record's glossary pass and `Glossary` lines against `CONTEXT.md` and its diff | 1 Finding |
| Questions | each question of the Session path against the request's text and the three kinds | none |
| Design | each business rule's module against its interface and its imports | none |
| Tests | each `Boundaries` line against its criterion and the code; the test files for private names and assertions on a fake | none |
| Repo Standards | the new code and tests against the files beside them | not assessable (nothing built yet) |

## Previous run

| Finding | Disposition | Now |
| --- | --- | --- |
| SR1-F2 | accept | resolved: design.md "Modules" now reuses `Money.from_str` |
| SR1-F4 | reject: card data never stored | not re-raised |

<!-- or: "First run." -->

## Findings

### SR2-F1 · The plan acknowledges a webhook before it persists the event
- **Dimension**: Production Risk · **Severity**: Blocker · **Confidence**: high
- **Where**: `design.md` "Components and Connectors", step 2 of the webhook flow; Spec `PAY-03`, Scenario `PAY-03.S1`; the grill decided to handle this risk (`D-payments.4`)
- **Problem**: The planned handler returns 200 before it writes the event to the outbox.
- **Evidence**:
  - `design.md` step 2 "acknowledge the request", then step 3 "save the event to the outbox"
  - `PAY-03.S1` covers a second delivery, not a failure between steps 2 and 3
  - `graphify query "outbox save"`: no existing handler writes the outbox first
- **Failure scenario**: the database times out at step 3, Stripe has seen 200 and never retries, so the payment update is lost for good.
- **Recommendation**: Persist to the outbox first, then acknowledge, and add a Scenario for a failed write (need: `D-payments.4`).
- **Would change my mind**: a Decision that accepts losing a webhook on a failed write.
- **Disposition**: _(pending)_

<!-- SR2-F2 (Major, Verification) follows in the same shape. A Change Review Finding cites `file:line` in
     Where and Evidence, and may cite a Sonar rule and issue key. -->
````

## Rules

- **IDs** carry the run: `SR<n>-F<k>` for a Spec Review, `CR<n>-F<k>` for a Change Review. Never reuse an ID.
- **Order** Findings Blocker first, then Major, Minor, Cosmetic.
- **Severity**:
  - **Blocker**: data loss, security or privacy exposure, wrong money or state, a Redundant Feature, or a flaw that invalidates the plan.
  - **Major**: wrong behavior in a plausible case, a missing test for a failure mode the Spec handles, an Implementation-Coupled Test on core logic, a Semantic Duplicate of non-trivial logic, a false Claim.
  - **Minor**: any other Smell Baseline judgment call, a local duplicate, unclear naming, a small gap.
  - **Cosmetic**: wording and format.
- **A recommendation that adds something** (a requirement, Scenario, test, guard, type or step) names the need it serves or a concrete failure case: who or what triggers it and what goes wrong. When the Finding can also be resolved by removing something, offer the removal.
- **Confidence**: `high` when you read the text or code, or ran the query, that proves it; `medium` when one link is inferred; `low` when it is a suspicion. A low-confidence Finding names the check that would settle it.
- **Evidence** is quoted, located and reproducible: `file:line`, a plan section, a Spec or Scenario ID, a query and its result, a Sonar rule and issue key. No location, no Finding. A Spec Review has no code to cite: it cites plan locations, and its evidence is the graph and the structural checks.
- **Decisions are cited by ID** in **Where**: the Decision ID and the Grilling Record that holds it. A dropped or contradicted answer cites both places: the Session path question and the Spec criterion, or the Decision ID and the code's `file:line`. A legacy decision is cited by its file name or entry number.
- **Would change my mind** names one checkable fact. It is the target when the user grills the Finding.
- **Disposition** stays `_(pending)_`. Only the main session fills it in, after the user decides.
- **Nine dimensions**, always all present. A dimension you could not assess is marked `not assessable (<why>)`, never left out and never guessed.

## Final message to the main session

After you write the file, reply with only this:

```markdown
## Spec Review SR2 · <feature>: 2 Findings (1 Blocker, 1 Major)

Report: `.specs/features/<feature>/spec-review-2.md`

| ID | Severity | Dimension | Finding |
| --- | --- | --- | --- |
| SR2-F1 | Blocker | Production Risk | The plan acknowledges a webhook before it persists the event |

<!-- one row per Finding, Blocker first -->

Not assessable: <dimensions and why, or "none">.
```

Next: write the report, then reply with the final message above.
