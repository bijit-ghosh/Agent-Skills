---
name: decision-rights
description: "Define which decisions an agent may make alone, which it must report, and which need a human, then widen or narrow that authority by measured agreement with human decisions. Use when setting autonomy levels, when an agent asks too often or oversteps, or before unattended work."
---

# Decision Rights

Autonomy is granted per class of decision, on evidence, and it can be taken back.

## Workflow

1. Find the existing decision-rights file and follow the project's location; otherwise propose `docs/decision-rights.md`. Host permissions and user instructions always take precedence; this file can narrow them, never widen them.
2. List the decisions that actually recur, from past questions, approvals, and corrections. Group them into classes narrow enough that being right on one predicts being right on the next: "patch-level dependency updates", not "dependencies".
3. Assign each class a level. Classify by the worst credible effect, not the usual one.

   | Level | Agent does | Fits |
   |---|---|---|
   | `ask` | Recommends, then waits | Irreversible, outward-facing, costly, or untested classes |
   | `act_and_report` | Acts, logs, and tells the human | Reversible classes with measured agreement |
   | `act` | Acts and logs | Reversible classes with a clean audited record |

   Start every new class at `ask`. Deleting data, spending money, publishing, changing access, and editing principles, goals, or this file stay at `ask` unless the owner explicitly decides otherwise.
4. Write limits beside each class: scope, spending or size cap, and what forces a stop. Escalate whatever the level when principles conflict or do not decide, evidence is missing, the situation falls outside every class, or an action's effect is unknown.
5. Make escalations cheap to answer: the decision, a recommendation with its reason, the best alternative, and what happens if nobody replies. Carry on with work that does not depend on the answer. Silence is not approval.
6. Earn autonomy in shadow. On `ask` decisions, record the agent's choice before the human's is known, then compare. Screen the class with the bundled [gate](scripts/autonomy_gate.py), which reads the decision log; see the [gate contract](references/gate-contract.md). A positive result makes the class eligible. The owner grants the level, one step at a time.
7. Keep auditing after delegation. Have a human review a random sample without choosing the easy ones. Return the class to `ask` immediately on a critical error, and when the gate stops passing or the principles, the model, or the agent's tools change materially.

## Deliverable

A versioned decision-rights file listing each class, its level, limits, evidence, who granted it, and when. Report classes that were promoted, demoted, or lack evidence.
