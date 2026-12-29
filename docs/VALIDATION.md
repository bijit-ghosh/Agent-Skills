# Collection validation

The [20-skill catalog](../catalog.json) passed [four CI jobs at 5da56ad](https://github.com/bijit-ghosh/Agent-Skills/actions/runs/52517557402). The current suite also checks the bundled files against a fresh install and checks that the [22 review scenarios](../evals/README.md) cover all 20 skills. These scenarios remain unexecuted. See [current CI](https://github.com/bijit-ghosh/Agent-Skills/actions/workflows/validate.yml) for results by commit.

## Historical validation of the 15 delivery skills

Executed locally on 10 November 2026 in a Windows workspace with the bundled Python runtime. This records utility and packaging checks, not model performance.

| Check | Observed result |
|---|---|
| `python scripts/validate.py` | Passed: 15 catalog entries, metadata consistency, standalone Markdown references |
| `python -m unittest discover -s tests -v` | 19 passed, 0 failures, 0 errors |
| `python -m unittest discover -s benchmark -p "test_*.py" -v` | 9 passed, 0 failures, 0 errors |
| Local skill-creator `quick_validate.py` | All 15 skill folders passed |

The new tests exercise installation preservation and rollback, path validation, missing resources, quality regression, critical failures, incomplete trials, mismatched evidence, missing token usage, protected-set rejection, and malformed metrics. Synthetic comparison values in the tests are fixtures, not observed model results.

The first utility run encountered five filesystem errors because the sandbox's default temporary directory was inaccessible. Re-running with `TMP` and `TEMP` pointing to an authorized workspace temporary directory passed. No assertions were removed to resolve the environment issue.

The external skill-creator validator is optional and belongs to the local Codex installation; repository checks require only Python 3.10+. Generated Codex UI metadata was checked alongside the skill entrypoints.

The [CI workflow](../.github/workflows/validate.yml) executed successfully on Windows and Linux with Python 3.10 and 3.12 for commit `a976ea0`: [all four jobs passed](https://github.com/bijit-ghosh/Agent-Skills/actions/runs/42814103410). Each job ran the repository validator and both test suites. This evidence covers that revision; consult [current workflow runs](https://github.com/bijit-ghosh/Agent-Skills/actions/workflows/validate.yml) for subsequent changes.

## Limits of the current evidence

- Behavioral effectiveness of all 20 skills in real coding-agent sessions.
- A model comparison against the reference repository.
- Token savings, production safety, or continuous recursive improvement.
- Live provider API integration or end-to-end compatibility with every agent client. The [integration guide](AGENT-INTEGRATION.md) records documentation-checked discovery paths separately from executed checks.

Existing [provider preflight records](../benchmark/README.md) remain blocked with zero inference calls. A protected final evaluation and an authenticated live model run are separate work.

## Decision log and autonomy gate, 29 December 2026

With the decision log and autonomy gate added to `decision-evals`, these checks ran locally on Linux:

| Check | Observed result |
|---|---|
| `python scripts/validate.py` | Passed with 20 catalog entries |
| `python -m unittest discover -s tests -v` | 31 passed, including 9 autonomy-gate and 3 collection tests |
| `python -m unittest discover -s benchmark -p "test_*.py" -v` | 9 passed |

The gate tests use synthetic records. No model session has tested the decision log or the gate separately, and scenario L22 is designed but unexecuted. Whether they improve decisions or allow more autonomy is not established.

## Project skills in live model sessions, 29 December 2026

The five project skills ran in Claude Code against a no-skill baseline. All five loaded correctly. Four met more of the declared criteria than the baseline; decision-boundaries showed little difference. This is a small test with cases written alongside the skills, so it does not establish project-level benefit. See the [method, results and limits](../evals/project-skills/README.md). The 15 delivery skills have not been tested this way.

## Whole collection in live model sessions, 29 December 2026

All 20 skills were then tested together in Claude Code. This found and fixed four problems: delivery-skill descriptions that rarely triggered, a gate that accepted a log with only one kind of answer, a missing link between replaced decisions, and a delivery plan that omitted rollback. See the [results and limits](../evals/collection/README.md). This replaces the statements above that the delivery skills and decision log had no live test. Production effectiveness is still not established.
