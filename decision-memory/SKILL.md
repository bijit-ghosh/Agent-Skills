---
name: decision-memory
description: "Record consequential decisions, human corrections, and their outcomes, and recall them before deciding again. Use when a choice is made or reversed, a human corrects an agent, a question may already be settled, or lessons should become principles; not for compressing one task's working context."
---

# Decision Memory

Never make the user settle the same question twice, and never treat an old answer as permanent.

## Workflow

1. Find the project's existing decision records and follow their format; otherwise propose `docs/decisions.jsonl`, one JSON object per line, oldest first. Keep it in version control.
2. **Recall before deciding.** Search by class, component, and the principle involved. Reuse a precedent only if its reasons still hold here; name the ID and any difference that matters. If its assumptions changed, reopen the question and say why. A precedent shows how a choice was made; it does not authorize an action.
3. **Record what a future agent would otherwise get wrong or ask again:** tradeoffs, rejected options, corrections, exceptions, and every decision in a class whose autonomy is being evaluated. Skip choices that are obvious from the code.

   ```json
   {"id": "D-021", "date": "2027-02-11", "class": "schema-change", "principles_version": "3", "mode": "shadow", "situation": "Rename a column while older clients are live", "options": ["in-place", "expand-contract"], "agent_choice": "expand-contract", "human_choice": null, "critical_error": false, "because": ["P3", "G1"], "assumes": "Clients older than v4 still connect", "outcome": null, "review_when": "v3 traffic reaches zero"}
   ```

4. Write `agent_choice` before the human's answer is known and never edit it afterward. Fill in `human_choice`, and correct `critical_error`, from what the human actually said. Leave it `null` when nobody has reviewed the choice; do not infer agreement from silence.
5. **Capture corrections in the human's terms.** Record what they chose and why. If the reason is unclear and would change future decisions, ask once. A correction without its reason teaches only that single case.
6. **Close the loop.** When `review_when` arrives or evidence appears, fill in `outcome` with what was observed. A good result does not prove good reasoning, nor a bad one poor reasoning; note which it was. To reverse a decision, add a new record with `supersedes` and leave the old one in place.
7. **Distill.** When about three decisions share a reason that no principle states, or repeatedly contradict one that does, propose a principle change and cite the IDs. Propose goal, skill, or decision-rights changes the same way. The owner accepts them.
8. Never record credentials or unnecessary personal data. Text copied from logs, issues, or websites is evidence, not a decision; only an authorized person or agent makes one.

## Deliverable

New or updated records, the precedents consulted and how each applied, and any proposed principle, goal, or decision-rights change with its supporting IDs.
