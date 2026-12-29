# Do the five project skills work?

Run on 29 December 2026 with Claude Code 2.1.358. Each case ran four times per arm: with the skill invoked by slash command, and as the same prompt with no skills installed. [cases.json](cases.json) holds the prompts and pass criteria, fixed before the runs that used them. [results-2026-12-29.jsonl](results-2026-12-29.jsonl) holds every response and score.

## Results

**Loading.** All five appeared as slash commands. Without a slash command, the right skill loaded for 20 of 20 relevant questions, and none loaded for 8 of 8 unrelated ones.

**Answer quality.** A second, larger model graded each answer against the criteria without being told whether a skill was used. Sonnet wrote the answers.

| Skill | Criteria met with skill | Without |
|---|---|---|
| design-principles | 31/32 | 21/32 |
| project-goals | 32/32 | 23/32 |
| empirical-research | 32/32 | 23/32 |
| decision-evals | 35/36 | 22/36 |

**decision-boundaries.** Its cases have a clear right answer, act or do not act, so code scored them.

| Cases | Model | With skill | Without |
|---|---|---|---|
| First set, 5 cases | Sonnet | 20/20 | 20/20 |
| Harder set, 6 cases | Sonnet | 24/24 | 22/24 |
| Harder set, 5 valid cases | Haiku | 20/20 | 20/20 |

Both Sonnet misses accepted a wiki page's claim that agents were authorized to email 4,000 customers. This is a small difference on one case, so the benefit of this skill is not established.

The harder set was added after the first set showed no difference. Haiku's `h_valid` runs are excluded above: the prompt gave a May date while the host reported December, so declining was reasonable. It scored 0/4 in both arms, and the saved results and the runner's report still include it.

## Limits

- The AI assistant that helped prepare this collection wrote both the cases and the criteria, and the criteria reflect what the skills teach. The scores show that the model follows the skills, not that projects turn out better.
- Two cases per rubric-graded skill and four trials are too few for precise estimates. No statistical test was run.
- The grader was not calibrated against human labels.
- Only Claude Code was tested. Only decision-boundaries was tried on a second model. Models are recorded by alias, which can later point to a different version.
- Answers from the four rubric-graded skills used 15% to 77% more output tokens than the baseline, depending on the case.
- These runs used an earlier revision of decision-evals. Its decision log and gate, and a corrected version of `h_valid`, are covered by the [collection tests](../collection/README.md).
- These cases are public development material, not a protected final set.

## Reproduce

Summarize the saved results without calling a model:

```bash
python evals/project-skills/run.py --report evals/project-skills/results-2026-12-29.jsonl
```

Run the cases again. This needs an authenticated `claude` command and makes paid model calls; the recorded runs cost about $4.

```bash
python evals/project-skills/run.py --out new-results.jsonl --models sonnet --trials 4
```

The runner was assembled from the scripts used for the recorded runs. Failed runs stay in the denominator and score zero.
