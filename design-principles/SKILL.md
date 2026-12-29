---
name: design-principles
description: "Create, apply, or revise a project's durable design principles: the ranked tradeoffs an agent uses to decide without asking. Use when recurring judgment calls lack a rule, principles conflict, or a decision needs justifying; not for one-off requirements or code style a linter can enforce."
---

# Design Principles

A principle earns its place by changing a decision. If nobody reasonable would choose the opposite, it is a slogan.

## Workflow

1. Find the existing principles file and follow the project's location; otherwise propose `docs/principles.md`. To apply principles to a decision, go to step 6.
2. Mine real choices before writing: architecture decisions, review comments, reverted changes, and corrections the user gave. Ask the user only about tradeoffs the evidence leaves open, using two concrete options from this project rather than "what do you value?"
3. Draft each principle in this form. Omit any that has no real decision behind it.

   ```markdown
   ### P3: Prefer recoverable over fast
   Choose: the slower path that can be undone, over the faster one that cannot.
   Because: a lost ledger entry cost us two days; a slow import costs minutes.
   Decided: kept soft deletes (D-014); rejected in-place migration (D-021).
   Does not apply: caches and other data we can regenerate.
   Status: accepted by <owner>, <date>
   ```

4. Rank them. Two principles will eventually conflict, and the order is what settles it. Aim for five to nine; merge or drop the rest.
5. Test before relying on them. Take past decisions that were not used to write the principles, hide the outcomes, and decide each from the principles alone. A wrong answer means a principle is missing, vague, or misranked. An answer the principles do not determine is a gap to report, not a pass. With too few unused decisions, say the set is untested.
6. To apply: name the principle that decides, the option it rejects, and any principle it overrides. If none decides, say so and escalate or research the question. Do not stretch a principle to justify a choice already made.
7. Agents propose changes; the owner accepts them. Revise when decisions keep contradicting a principle, not because one task found it inconvenient. Keep IDs stable, retire rather than reuse them, and bump the file's version whenever an edit could change a decision, because evidence gathered under the old version may no longer hold.

## Deliverable

A versioned, ranked principles file with accepted and proposed entries kept distinct, plus replay results: decisions tested, matched, mismatched, and undetermined. When only applying principles, a one- or two-sentence justification citing IDs.
