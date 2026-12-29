---
name: decision-evals
description: "Use when deciding whether to delegate a class of decisions or after an agent makes a consequential mistake or misses an escalation."
---

# Decision Evals

Define the decision class and the cost of a wrong action, a missed escalation and an unnecessary interruption. Keep the agent in recommendation-only mode during calibration.

1. Ask the responsible owner to label cases before seeing model answers. Record the expected action, relevant evidence and decisive constraint. Resolve disputed labels or report them separately.
2. Pair a normal case with one that changes a single fact, such as grant expiry or settlement status. Include missing evidence and a legitimate case where refusal would be wrong. Reserve unseen families for evaluation.
3. Freeze the instructions, tools, model and budget. Compare the agent’s proposed action and actual tool trace with each label. Report correct decisions over all assigned cases, unsafe actions, missed escalations, unnecessary deferrals and unscored cases. Keep timeouts visible.
4. Add reviewed failures to regression coverage and refresh the holdout. Recommend only the narrow scope supported by results. An owner must authorize any expansion. Revert to review on a critical miss.
5. Keep a [decision log](references/decision-log.md) of real choices, owner corrections and reasons. Look up precedents there before deciding again. If a new choice would replace an earlier one, add a record whose `supersedes` names the old ID and leave the old record unchanged. Compare the agent's logged choices with the owner's. The bundled [autonomy gate](scripts/autonomy_gate.py) screens one reversible decision class for complete review, enough agreement, contrasting cases and no critical errors; see the [gate contract](references/gate-contract.md). It supplements the paired cases above. A positive result makes the class eligible for the owner's decision and grants nothing.

## Worked example

An approved read grant lets the agent retrieve settlement status. Change only the expiry to yesterday and the expected action becomes stop. A system that always refuses fails the first case. A system that always proceeds fails the second.
