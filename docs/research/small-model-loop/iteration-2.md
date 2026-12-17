# Iteration 2 (run D)

Commit `bb71660`.

## Change

| # | Change | File | Answers |
|---|---|---|---|
| 9 | Every question is written in the reply's text, as the last thing in the turn. If a question tool fails, ask in text and end the turn. A question you could not ask is never yours to answer. | `grilling/SKILL.md` | run C |

## Run D

- **Grill:** the question tool was not called. GLM asked four questions in text, one per turn: where delete and search are used, what search matches, what deleting an unknown id answers, and the scope. Each had concrete options, a recommendation and what it binds.
- **Scope (change 1):** asked correctly: "Small" and "Full" were the same feature, differing only in the design document.
- **Phase stops:** GLM stopped after the spec and asked the Core question before writing the design.
- **Spec Review:** GLM said "this harness offers no agent of the type `spec-reviewer` (only `explore` and `general`)" and stopped. The agent was installed; opencode hides it from the list of agent types because its file says `hidden: true`. The rule "no agent, stop" made a listing detail block the review.
- **My mistake as the driver:** I then sent "accept all", a message that fits no state of the flow without a review. GLM read it as a waiver of the review and as Execution Approval, recorded that as a Decision, and started Execute. I stopped the run.
- Main session $0.20.

## What it showed

- Change 9 worked: questions in text, one per turn.
- Changes 1 and 2 worked in this run: the scope question was right, and what deleting means was asked.
- Two new problems: a hidden agent read as missing, and a stray message read as approval.

## Next

Start the named agent even when it is not listed, and stop only when the start fails. Never read another message as a waiver of the review or as the go-ahead. Also: an `Unchanged Behavior` criterion only when the user named the behavior (it came from a default again).
