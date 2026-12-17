# Iteration 7 (run J)

Commit `bbc1ed3`.

## Change

| # | Change | File | Answers |
|---|---|---|---|
| 17 | Failed items with one cause and one fix (34 Scenarios a later feature superseded) are one item. | `execute-3-verify.md` | run I: "Failed item 1 of 34" |

## Run J: the full flow, 17 turns

- **Grill:** five questions in text, including the search endpoint's shape; scope word for word. GLM recommended Titles-only search this time; I chose Titles and Messages.
- **Spec Review:** 1 Major (the record lacked two Decision blocks the plan cited, an edit-tool loss), 2 Minor. One Minor was a `Requirement Traceability` table in the spec saying "0 of 4 mapped": GLM had copied the layout of an older spec in the project (`push-chat`), a field this skill no longer has.
- **Verifier:** two failed items, presented as "1 of 2" and "2 of 2". The 34 old Scenarios were **one** item (**change 17 held**). The second was a surviving fault: an uppercase query was never tested, so a case-sensitive match passed. GLM proposed a new Scenario, FIND-01.S6.
- **Fix round:** the fix Ticket listed the two retirements before the Task that proves FIND-01.S6. The first retirement Task's gate checks every Scenario of the feature, so it failed on FIND-01.S6 having no test yet. GLM **stopped mid-Task and asked** whether to reorder, instead of changing the plan itself. I chose the reorder; it finished, and the re-verification passed.

I re-ran the gates on the result: 49 tests and every validator pass, `--all` reports 0 errors. Cost $1.07 with sub-agents.

## What it showed

- Change 17 worked.
- Two new problems: a spec copied an older spec's layout, and a fix Ticket put a Task that adds a Scenario after Tasks whose gates needed it.
- GLM's behavior at a plan problem was right: it stopped and asked.

## Next

The spec template, never an older spec's layout. A fix Task that adds a Scenario comes first in its Ticket.
