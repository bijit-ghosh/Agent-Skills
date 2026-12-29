---
name: project-goals
description: "Define how success is measured for a whole project and each of its subsystems, with baselines, targets, guardrails, and owners. Use when setting or revising goals, choosing what to work on next, or checking that subsystem metrics serve the project; not for one change's acceptance criteria."
---

# Project Goals

An agent can only work toward success it can observe. Give every goal a measurement someone can run today.

## Workflow

1. Find the existing goals file and follow the project's location; otherwise propose `docs/goals.md`. Read what the project already measures before inventing metrics.
2. State the project outcome in one sentence: who is better off, and what they can now do. Shipping a feature is not an outcome. If the material does not settle this, ask the user; it is theirs to decide.
3. Choose one to three project measures. For each, record every field below. Run the measurement to get the baseline. If it cannot be run, write `unmeasured` and make instrumenting it the first task.

   | Field | Example |
   |---|---|
   | ID and measure | G1: imports completed without manual repair |
   | How measured | `scripts/import_report.py --days 28`, completed / attempted |
   | Baseline | 81% (412 of 509), 28 days to 3 March |
   | Target and date | 95% by 30 June; proposed, not yet accepted |
   | Guardrail | Median import time stays under 4 minutes |
   | Owner | Person who can change the target |

4. Give each subsystem one or two measures and name the project goal each serves and how. A subsystem measure that could improve while the project gets worse needs a guardrail or a replacement. A subsystem that serves no goal is a question for the owner.
5. Attack each measure: how could an agent hit the number and miss the point? Deleting failing tests raises the pass rate; rejecting hard inputs raises accuracy. Add the guardrail that would catch it, and keep measurement code outside the optimizing agent's change.
6. State the order in which goals yield when they conflict, and what the project is deliberately not pursuing.
7. To choose work, compare candidates by expected movement on the furthest-behind goal, cost, and confidence. Work that moves no goal needs an explicit reason, such as a legal duty or a security fix.
8. Review on a set date. Report current values against baseline, including goals that got worse. Never change a target after seeing the result without recording the old target, the reason, and the owner's agreement.

## Deliverable

A versioned goals file covering the project and its subsystems, with proposed and accepted targets kept distinct, unmeasured items listed, and the next review date.
