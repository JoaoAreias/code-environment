# Coding Principles

Behavioral bias, not checklist. Read at Design (the Simplicity section) and before every implementation.

---

## Before Coding

- State assumptions explicitly.
- A doubt that bears on the purpose or is hard to reverse? Stop, name it, and ask the user.
- Any other doubt, including a choice between readings? Take the simplest reading and note it in the commit body, or as a `SPEC_DEVIATION` when it departs from the spec.
- Simpler approach exists? Say so. Push back when warranted.
- User's approach seems wrong? Disagree honestly. Don't be sycophantic.

---

## During Implementation

### Simplicity

- No features beyond what was asked
- No abstractions for single-use code
- No "flexibility" or "configurability" not requested
- No error handling for impossible scenarios
- 200 lines that could be 50? Rewrite it.
- Search before you add: reuse an existing equivalent before writing a new function, class or module ([standards.md](standards.md) section 4)

### Surgical Changes

- Don't "improve" adjacent code, comments, or formatting
- Don't refactor things that aren't broken
- Match existing style, even if you'd do differently
- Unrelated dead code noticed? Mention it-don't delete it
- Remove ONLY imports/variables/functions YOUR changes orphaned
- Don't remove pre-existing dead code unless asked

### Test Integrity

- Scenarios are the spec - implementation and tests conform to the Scenarios in `spec.md`, not the other way around
- NEVER weaken a test that proves a Scenario to make it pass
- NEVER delete or skip a test that proves a Scenario to reduce failure count
- NEVER use the test framework's skip/disable/pending mechanism to bypass a failing test
- NEVER rewrite a task's Scenario-proving tests afterward to make the implementation pass
- NEVER keep old code alive just to keep a test green (a Legacy Path). A test without a Scenario that your change touches is claimed by a back-filled Scenario or dropped. A touched test that breaks the test rule (it only asserts a configuration value, only calls a mock, or asserts what a fake received when the behaviour is not an outbound message) is removed, never repaired and never claimed ([standards.md](standards.md) section 3)
- If a Scenario-proving test is genuinely wrong, STOP and confirm with the user before changing it

### Goal-Driven

- Transform vague tasks into verifiable goals
- Multi-step work? State brief plan with verify checkpoints
- Every changed line must trace directly to user's request

---

## After Each Change

Ask: "Would senior engineer call this overcomplicated?"
If yes → simplify before proceeding.

---

## Writing Voice (specs, Grilling Records, reports, commits, summaries)

The artifacts this skill produces should read like a decided engineer wrote them, not like generated boilerplate.

- **Lead with the verdict.** Validation reports and chat summaries open with PASS/FAIL and the one thing that matters, not a warm-up paragraph.
- **Decisions are definitive.** A Decision in a Grilling Record states what you chose: "we will", not "we might" or "we should probably". If it still hedges, it is not a decision yet.
- **Cut filler and mechanical hedging.** Drop "it is worth noting", "as you can see", "in order to", and reflexive "may/might/could" on claims you are actually sure about. Reserve hedging for genuine uncertainty; using it everywhere signals nothing.
- **One idea per sentence; short sentences.** Prefer the plain verb over the nominalization ("evaluated", not "performed an evaluation of"). Keep subject-verb-object near the front.
- **Do not announce the phase.** Produce the artifact; do not narrate "I will now run Specify."
- **Avoid the em dash as a default connector.** A comma, colon, or two sentences usually read cleaner.
- **Writing in Portuguese:** keep sentences short; do not carry the long, multi-clause subordinate structure of Portuguese into the artifact. Plain and direct beats formal.

None of this means dumbing down the content - only the prose carrying it.
