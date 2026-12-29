---
name: design-principles
description: "Use when a team needs a durable rule for a recurring design trade-off or conflicting architectural choices."
---

# Design Principles

Start with a decision the team keeps reopening. What did each option protect, and who would bear the cost of a wrong choice?

1. Read the relevant requirements and two contrasting decisions. Separate mandatory constraints from preferences. If the evidence comes from one incident, call the rule provisional.
2. Write the rule as “When …, prefer … because …, unless …”. Name the observable condition that changes the answer. Keep numeric targets in the project goals.
3. Apply it to the original choice and a counterexample. If the rule justifies both answers under identical conditions, narrow it. If approved rules conflict, show the trade-off to the responsible owner.
4. Record the scope, source, approval status and review trigger. A proposed principle cannot override an existing policy.

## Worked example

A payment timeout leaves settlement unknown. Reconcile against the processor before issuing another refund. A definitive rejection before submission permits a new attempt under the existing retry policy. A slow response alone never establishes rejection.
