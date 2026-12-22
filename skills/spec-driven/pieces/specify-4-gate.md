# Specify 4: The Closure Gate

The spec is written. Before you present it, run the gate. It is the same at both scopes.

## 1. The judgment checks

1. **One reading, one outcome.** Every criterion has a single interpretation and a precise expected outcome. A criterion that reads two ways goes to the user only when the ambiguity bears on the purpose; otherwise pick the reading yourself and record it as an Assumption with its reason. A criterion with an undefined outcome is split or given a precise one.
2. **Nothing left open.** Every question that came up in the grill is answered by the user, or recorded as an Assumption with its chosen default, or is a `Decided by: agent` Decision in the record.
3. **The criteria as a set.** Every criterion can be sound alone while the set is not:
   - **Two criteria that conflict.** For some input or state, two criteria cannot both hold: one declines an expired card, another approves every payment under 5.00, and an expired card pays 3.00. Change or remove one of them, and ask the user which when the choice bears on the purpose.
   - **Surprising behavior.** Read together, the criteria allow or forbid something the user would find surprising: nothing bounds a refund, so it can exceed the payment. Put it to the user as one question that names the concrete case. Write a criterion for it only when the user asks for one.

Fix what the checks find in place. The gate clarifies this feature's behavior; it never invents a requirement.

## 2. The script

Run `python3 {{SPEC_DRIVEN_DIR}}/scripts/validate_spec.py <feature>`. It checks the required sections, that every criterion has an ID, a SHALL and a Scenario, that every Scenario has Given, When and Then, and that the Assumptions rows are filled. A non-zero exit means fix the spec and run it again.

## 3. Present the spec

Show the user the spec's path, the purpose and core in one line, and the criteria by ID with one line each. Then list the edge-case Scenarios you added (the IDs the `Boundaries` lines name without a question), and the defaults you settled while writing Scenarios, one line each, so the user can strike or change any of them in one reply. Their agreement is provisional: it means "continue planning", never "build".

Next: end the turn. After the user replies, run the phase-start command for `design`, or for `tasks` when the feature is Small and holds no architectural choice.
