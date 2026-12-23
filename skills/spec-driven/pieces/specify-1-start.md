# Specify 1: Before and During the Grill

Specify is the grill: one question per turn until you and the user share an understanding of the feature, with every answer written into the Grilling Record as it comes. Only then is `spec.md` written.

## 1. Before the first question

**The phase-start block.** You ran `python3 {{SPEC_DRIVEN_DIR}}/scripts/phase_start.py specify <feature> --paths <the paths the feature will touch>`. On a `STOP:` line, show it to the user and stop; for a missing graphify, ask them to install it. Everything the block lists is given:

- A `Binding Decision:` line is a rule the feature follows. Open its record when its title bears on the feature. Never ask the user to decide again what an active Decision decides. If the feature has to contradict one, that conflict is a grill question that names the Decision ID.
- The `Glossary` lines are the glossary's terms, Relationships and Rules. They feed the glossary pass of the `grilling` skill: the table that sets the request beside each of them.
- A `Legacy decision source:` line names older decisions. Read the parts that touch the feature's paths.
- An `Unreadable Grilling Record:` line, or no block at all, sends you to [the read rule](../triggers/decisions.md).

**Discovery.** Run the two listings from the repository root:

```sh
fd -H --no-ignore-vcs -t d --max-depth 3 -E .git -E node_modules -E .venv -E venv
fd -H --no-ignore-vcs -t f --max-depth 1
```

Read both yourself, without filtering by name: a name filter finds only the flows you already know. Look for planning or decision material from other flows: another tool's specs, RFCs, PRDs, design documents, decision logs, agent rule files. Drill into such a folder (`fd . <dir>`) and read what bears on the feature. If `fd` is not installed, ask the user to install it; do not substitute `find`, `ls -R` or `git ls-files`.

**Search before adding.** Before you add any capability, component, or exported function, class or module, look for an existing equivalent, and reuse or extend it when it fits:

1. `graphify update .` after you change code; the block refreshed the graph once.
2. `python3 {{SPEC_DRIVEN_DIR}}/scripts/graph_queries.py symbols --match <concept words and synonyms>`. Search by concept ("money,amount,cents,parse,decimal"), not only by the name you planned.
3. `graphify query "<question>"` and `graphify explain "<candidate>"` to see how a candidate is used.
4. `rg` for literal domain terms the graph cannot see: string keys, config names, SQL.
5. Read the candidates. Build new only when none fits.

A capability the codebase already provides is a **Redundant Feature**, the costliest planning mistake. The queries and findings go into the spec's `## Existing Capabilities` section.

**Repo Standards.** Read the rule files and lint configs the block lists. The sources and each rule that touches the feature go into the spec's `## Standards` section, with the binding Decisions by ID.

**The two sibling skills.** Load `grilling` (what is asked) and `domain-modeling` (what is written) by name with your harness's skill tool, or read their `SKILL.md` files from the skills folder beside spec-driven. If neither works, stop and tell the user to install them.

**A record to continue.** A feature has one Grilling Record. If the block's `Feature record:` line or `.specs/decisions/` shows a `draft` record for this feature, resume it: take every answer in its Session path as given, and ask the next unanswered branch. If the feature grows out of a record with `Specs: none` that the user names, continue that record. Otherwise the record is created at the first answer.

**A plan written elsewhere.** If the input is a plan written outside spec-driven (a teammate's PRD, RFC or design document, another tool's spec folder), or the feature's `spec.md` has no `**Grilling Record**:` line, open [foreign plans](../triggers/foreign-plan.md).

## 2. Your first message

1. If `fd` is missing, the message asks for it and holds nothing else.
2. Outside material that bears on the feature is named first, by path: "I found `.kiro/specs/payments/`, which covers payments."
3. A Redundant Feature is named by path ("`src/export/csv.py` already exports orders to CSV"), and the message's one question is what the user needs beyond it.
4. Otherwise the message shows the glossary pass, and ends with the first grill question, or the next unanswered branch of a draft.

## 3. The grill

Run the interview by the `grilling` rules, in this order:

1. The Redundant Feature question, when there is one.
2. The purpose.
3. The rows of the glossary pass that say `changes` or `undecided`.
4. The domain and the other questions, with the risk check.
5. The scope, as the last question.
6. The shared-understanding check, right after the scope question.

**What the grill settles.** Ask until you can write every acceptance criterion without guessing: the purpose, and the core (the part of the feature that answers the purpose, in the glossary's terms); what is in scope and what is out; and the behavior that bears on the purpose or is hard to reverse. Any other branch is a menial default.

**What, not how.** Raise only ideas that change what is built. Patterns, libraries and code structure are how it is built; Design raises them.

**A fixed boundary.** The grill adds no capability. An idea that belongs to another feature becomes an Out of Scope row with reason `deferred`. A product the user points at ("like X") goes into `## References`.

**The risk check.** Check these risks one by one against the feature: input validation and bounds; failure and partial failure; idempotency, retries and duplicates; auth boundaries and rate limits; concurrency and ordering; data lifecycle and expiry; copies that go stale (another open page, a cache, a subscriber); observability; an outside dependency failing; state-transition integrity. For each, write one line into the record's Context under `Risks`, never into the spec: the concrete case (who or what triggers it, what goes wrong), `no case`, or `settled by D-<slug>.N` when an active Decision settles it. Every unsettled case is one question with two options: "handle it", with the simplest handling, which becomes a criterion with a Scenario for the failure mode; or "accept the risk", which becomes a Decision and no criterion.

**The scope.** Ask it in these words, adding to your recommendation one line of reasoning tied to the purpose and the domain model:

> What scope does this plan get? (a) **Small**: no design document. (b) **Full**: a design document is written before the tasks. Both build exactly the same feature.

Recommend Small for a change you can state in one sentence that touches about three files and holds no architectural choice; otherwise Full. A business rule that has no module of its own yet is an architectural choice; an Interface file the block lists is no home for one. What gets built is never a scope option: it is settled by the questions before this one. The user confirms or corrects it. After that you never change the scope without asking.

**After "decide the rest".** Write nothing to `spec.md` until the user replies to your list of defaults. The scope question and the shared-understanding check are still asked after it.

Next: end the turn with a question; when the user confirms shared understanding, open [`specify-2-write.md`](specify-2-write.md).
