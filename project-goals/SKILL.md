---
name: project-goals
description: "Use when defining project success, connecting subsystem objectives to user outcomes or checking whether a local metric is misleading."
---

# Project Goals

Ask who should see a difference and what they should be able to do. Pick one primary outcome for the decision.

1. Define the population, unit, numerator, denominator, time window and authoritative data source. Include failed and still-open cases. Explain how late outcomes are handled.
2. Map each relevant subsystem to one signal and explain how it could change the outcome. Identify a way each signal could improve while the user experience gets worse.
3. Capture the measured baseline, target, owner and review date. Mark missing values unknown. Distinguish proposed targets from approved ones.
4. Set a hard guardrail and a decision rule for incomplete evidence. Report the outcome, subsystem signals and guardrail breaches separately.

## Worked example

For each weekly cohort of approved refunds, measure the fraction settled within 48 hours after allowing every request that observation window. Count unique refund IDs once. Keep unresolved cases in the denominator. Queue age helps diagnose delays. Any duplicate payout stops expansion, even if settlement gets faster.
