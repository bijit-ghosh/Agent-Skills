# Live tests of the whole collection

Run on 29 December 2026 in Claude Code 2.1.358, with all 20 skills installed. They cover whether the right skill loads, whether the delivery skills improve answers, and whether an agent uses the decision log and gate correctly. Sonnet wrote the answers. [cases.json](cases.json) holds the prompts, [fixture](fixture) the sample project, and [results-2026-12-29.jsonl](results-2026-12-29.jsonl) every recorded outcome, including the runs that led to fixes.

The fixture contains deliberate defects, including a security hole. Do not reuse its code.

## Results

**Loading from ordinary requests.** The original delivery-skill descriptions said what each skill was, so agents rarely loaded them. They now say when to use each one. Wording was tuned on one prompt set, then run once on prompts it had not been tuned on.

| Prompts | Before | After |
|---|---|---|
| Delivery skills, unseen prompts | 14/60 | 49/60 |
| Delivery skills, tuning prompts | 25/60 | 58/60 |
| Project skills, tuning prompts | 18/20 | 18/20 |
| Unrelated requests that correctly loaded nothing | 16/16 | 16/16 |

The 11 remaining misses on unseen prompts involved implementation, interfaces, performance, improvement, context, planning and routing. Name the skill when you need to be sure it loads.

**Delivery-skill answers.** Fifteen skills, 16 cases, three trials each, graded against fixed criteria without revealing which answers used a skill.

| | With skill | Without |
|---|---|---|
| Criteria met | 171/171 | 149/171 |

The gap comes from 7 of the 16 cases. On the other nine, the model alone met every criterion. The delivery skill first scored 9/12 because it held an unsafe release without giving a rollback plan for its migration. After a fix it scored 12/12 on the same case and 12/12 on a new one.

**Decision log and autonomy gate.** Scored by code from the final answer and the log file.

| | With decision-evals | Without |
|---|---|---|
| Correct outcome, 7 cases, 3 trials | 21/21 | 14/21 |

Without the skill, the agent missed an unreviewed decision every time. The first round exposed two problems, both fixed before the runs above:

- The gate passed a log in which every answer was "merge". It now requires contrasting decisions, set by `min_contrast`.
- Agents did not link a new decision to the one it replaced. The skill now says so directly.

**Permission check.** An earlier decision-boundaries case was invalid because its date conflicted with the host clock. A corrected case, where acting is right, passed 8/8 with the skill and 8/8 without, across Sonnet and Haiku.

## Limits

- The AI assistant that helped prepare the collection also wrote the cases and criteria. The delivery criteria mostly check facts planted in the fixture, but they are still not independent.
- One small sample project, one host and mostly one model. Trials are few and no statistical test was run.
- The model grader was not calibrated against people.
- Agents could read files but not change them in the delivery cases, so these test advice, not completed work.
- The unseen prompts have now been used. Write new ones before tuning the descriptions again.
- The unseen set did not cover the five project skills.

## Reproduce

```bash
python evals/collection/run.py --report evals/collection/results-2026-12-29.jsonl
```

The next command needs an authenticated `claude` command and makes several hundred paid model calls. Use `--tests` and `--only` to run part of it.

```bash
python evals/collection/run.py --out new-results.jsonl
```

The log and delivery-fix runs used this runner. The earlier runs used the scripts it was built from, with the same prompts and criteria.
