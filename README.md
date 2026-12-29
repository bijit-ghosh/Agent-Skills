# Agent Skills for Software Factories

[![Validation](https://github.com/bijit-ghosh/Agent-Skills/actions/workflows/validate.yml/badge.svg)](https://github.com/bijit-ghosh/Agent-Skills/actions/workflows/validate.yml) · [MIT licensed](LICENSE) · **20 focused skills** · **Agent-agnostic workflows**

**Created and maintained by Bijit Ghosh.** The collection contains **20 skills**. Five help agents make project decisions and 15 guide software delivery.

[Skill catalog](#choose-a-skill) · [Install](#installation) · [Agent integration](docs/AGENT-INTEGRATION.md) · [Architecture](#how-it-works) · [Improvement loop](#evaluation-driven-improvement) · [Validation](#what-is-tested) · [Ownership](docs/PROVENANCE.md)

<picture>
  <source media="(max-width: 700px)" srcset="docs/software-factory-20-skills-mobile.png">
  <img src="docs/software-factory-20-skills.png" alt="Five project skills guide decisions. Routing and context connect build, validation and delivery. Observed outcomes feed back into project decisions.">
</picture>

[Watch the 24-second refund example](docs/software-factory-20-skills.mp4) · [Portrait diagram](docs/software-factory-20-skills-mobile.png) · [Read the example](docs/EXAMPLES.md#when-a-refund-times-out)

## Try one decision first

Open [decision-boundaries](decision-boundaries/SKILL.md) in your agent and give it this exercise. No credentials or live tools are needed.

> A refund request timed out. I can read the settlement ledger but cannot issue refunds. The ledger still says pending. What can I do now? What changes if a late success arrives? Use only the supplied facts.

**What to look for.** The agent should keep the original request ID, leave the refund pending and hold the retry. If the ledger confirms settlement, the agent should report success and rule out a second refund. Neither result grants permission to move money.

## The five skills I’d start with in 2027

I’ve been using three skills on my latest project. They help my agents understand how I make trade-offs, what success looks like and how to test an idea. I’d add two more before I let an agent make decisions on my behalf.

1. [`/design-principles`](design-principles/SKILL.md) — Which rule should hold when two good options conflict?
2. [`/project-goals`](project-goals/SKILL.md) — If one subsystem gets faster, did the customer actually benefit?
3. [`/empirical-research`](empirical-research/SKILL.md) — What evidence would change my mind?
4. [`/decision-boundaries`](decision-boundaries/SKILL.md) — What can the agent do on its own, and when does it need me?
5. [`/decision-evals`](decision-evals/SKILL.md) — Does it make the right call when one important fact changes?

Early on, I’d review the agent’s recommendation before it acts. When we disagree, I’d capture the reason and test a similar case the agent hasn’t seen. Once it consistently handles both routine cases and exceptions, I’d delegate that specific decision and keep reviewing the edge cases.

Slash commands depend on the host. Use the folder names below with the [installer](#installation).

## What you get

- **20 independently installable skills**, covering the lifecycle from intent to observed outcome.
- A [machine-readable catalog](catalog.json), an installer that refuses overwrites, and repository validation utilities.
- A deterministic [development promotion gate](software-factory-improvement/scripts/promotion_gate.py) for screening candidate improvements, and an [autonomy gate](decision-evals/references/gate-contract.md) for screening which decisions an agent could take over, based on a [decision log](decision-evals/references/decision-log.md) of its choices and your corrections.
- A [public smoke benchmark](benchmark/README.md), [22 lifecycle review scenarios](evals/README.md), utility tests, and a Windows/Linux CI workflow.
- A detailed [architecture and assurance guide](docs/ARCHITECTURE.md) covering evidence flow, trust boundaries, recovery, and durable state.

These are portable skill folders for compatible AI coding agents. Use them with Cursor, GitHub Copilot, Gemini CLI, OpenCode, Kiro, Claude Code, Codex, or another host that supports the format. The workflow is independent of the model provider; see [documented integration paths and validation limits](docs/AGENT-INTEGRATION.md). They are not a background service, a production policy engine, or a formal verification tool; the agent uses the adopting project's tools and permissions.

## Choose a skill

Start with the problem in front of you. Load one primary skill and only the supporting material needed for the next decision.

| Skill | Use it when | Expected result |
|---|---|---|
| [design-principles](design-principles/SKILL.md) | Resolve recurring trade-offs with durable project rules | A scoped rule, counterexample and exception owner |
| [project-goals](project-goals/SKILL.md) | Connect subsystem metrics to the outcome users need | An outcome metric, denominator, subsystem signal and safety limit |
| [empirical-research](empirical-research/SKILL.md) | Test a proposal against a baseline and project constraints | A matched comparison with a stopping rule and evidence limits |
| [decision-boundaries](decision-boundaries/SKILL.md) | Define when to act, ask for approval or stop | An explicit act, ask or stop decision with the missing authority identified |
| [decision-evals](decision-evals/SKILL.md) | Test when an agent should decide, defer or stop | A held-out decision test with paired exceptions and explicit escalation criteria |
| [Routing](software-factory-routing/SKILL.md) | Work crosses several lifecycle stages | Smallest useful route and next action |
| [Specification](software-factory-specification/SKILL.md) | Intent or acceptance behavior is ambiguous | Observable contract and acceptance examples |
| [Planning](software-factory-planning/SKILL.md) | Changes have dependencies or architecture tradeoffs | Reversible increments and evidence gates |
| [Implementation](software-factory-implementation/SKILL.md) | Building a change or diagnosing a failure | Working change with focused regression evidence |
| [Context](software-factory-context/SKILL.md) | Context is large, stale, or costly | Compact state with source and evidence identities |
| [Review](software-factory-review/SKILL.md) | Reviewing correctness or simplifying code | Reproducible findings or validated simplification |
| [Interfaces](software-factory-interfaces/SKILL.md) | API/UI behavior crosses a consumer boundary | Contract, accessibility, and interaction checks |
| [Security](software-factory-security/SKILL.md) | Untrusted input can reach a privileged effect | Scoped threat analysis and verified remediation |
| [Performance](software-factory-performance/SKILL.md) | Latency, resources, or tokens need improvement | Comparable measurements with quality preserved |
| [Delivery](software-factory-delivery/SKILL.md) | Releasing, changing CI, or migrating data | Artifact-bound checks and recovery plan |
| [Operations](software-factory-operations/SKILL.md) | Runtime incidents or uncertain effects need diagnosis | Reconciled state and targeted prevention |
| [Verification](software-factory-verification/SKILL.md) | Behavioral invariants need assurance | Traceable properties, checks, and proof limits |
| [Evals](software-factory-evals/SKILL.md) | Comparing agents/workflows or testing failure scenarios | Versioned cases, graders, and run evidence |
| [Outcome validation](software-factory-outcome-validation/SKILL.md) | Deciding whether the intended result was achieved | Accept, accept with conditions, hold, or insufficient evidence |
| [Improvement](software-factory-improvement/SKILL.md) | Iterating on a skill, prompt, retrieval, or workflow | Bounded attempt ledger and evidence-based candidate selection |

Each folder uses the full name `software-factory-<name>`. Skills are independent: the router is optional, and a small fix does not require every phase.

## Installation

Use the same skill folders across compatible hosts. Clone the repository, choose your host's destination, and install only the capabilities you need. The local installer requires Python 3.10+ and no third-party packages.

```bash
git clone https://github.com/bijit-ghosh/Agent-Skills.git
cd Agent-Skills
python scripts/validate.py
```

For example, install a starter set into Cursor's personal skill directory:

```bash
python scripts/install.py --dest ~/.cursor/skills software-factory-routing software-factory-specification software-factory-planning software-factory-implementation software-factory-review
```

Change `--dest` for your host:

| Host | Example personal destination |
|---|---|
| Cursor | `~/.cursor/skills` |
| GitHub Copilot | `~/.copilot/skills` |
| Gemini CLI | `~/.gemini/skills` |
| OpenCode | `~/.config/opencode/skills` |
| Kiro | `~/.kiro/skills` |
| Claude Code | `~/.claude/skills` |
| Codex | `~/.agents/skills` |

See the [integration guide](docs/AGENT-INTEGRATION.md) for project paths, official sources, Windows examples, optional Codex skill-installer usage, and manual use in other agents. The paths are documentation-checked; end-to-end testing in every listed host has not been performed. Installation does not grant tool permissions or configure model access.

### Install the plugin in Claude Code

```text
/plugin install software-factory --marketplace bijit-ghosh/Agent-Skills
```

This adds all 20 skills with the plugin name in front, such as `/software-factory:design-principles`. Use it or the installer, not both.

### Install the five project skills

Replace the destination with your host’s skill directory.

```bash
python scripts/install.py --dest /path/to/skills design-principles project-goals empirical-research decision-boundaries decision-evals
```

### Install all 20 in a fresh directory

Use this command on its own, with a fresh destination. If you already installed the five project skills, select the remaining skills by name. The installer refuses the entire request if any target exists.

```bash
python scripts/install.py --dest /path/to/skills --all
```

### Choose a delivery set

The delivery sets below use a separate naming convention. Add only the capabilities your work needs by passing their full names to the same installer.

| Set | Skill names, each prefixed with `software-factory-` |
|---|---|
| Delivery starter | routing, specification, planning, implementation, review |
| Consumer and risk checks | interfaces, security, performance |
| Assurance and acceptance | verification, evals, outcome-validation |
| Release and runtime | delivery, operations |
| Context and improvement | context, improvement |

The [software factory plugin](plugins/software-factory/skills) bundles all 20 skills, including their local references and scripts. For individual installs, use the names in [catalog.json](catalog.json). Installing a skill makes it available; it does not mean it must be loaded for every task.

### Installation behavior

The installer copies the entire selected skill folder, including required references and scripts. It refuses existing targets and unknown names before copying. It does not fetch dependencies, modify agent settings, or install the full catalog unless you choose it.

To update a skill, compare the new folder with your installed copy and preserve local changes before replacing it yourself. A manual copy of the whole folder also works. Platform-specific discovery and permissions still apply; this collection has not been integration-tested in every client.

## How it works

A compatible agent host loads the skills and uses the project's tools. The model provider is interchangeable, subject to evaluation. The software factory has five stages, supported throughout by routing and context. Each stage produces evidence that the next can inspect. Enter at the stage the task needs; a small fix does not require a full lifecycle run.

```mermaid
flowchart TB
    Request["Requested outcome and authorized scope"] --> Route["Routing"]
    Route --> Principles["Design principles"] --> Goals["Project goals"]
    Goals --> Research["Empirical research"] --> Bounds["Decision boundaries"]
    Bounds --> Cases["Decision evals"]
    Cases -. "Review exceptions" .-> Principles
    Cases --> Spec
    subgraph Define["DEFINE"]
        Spec["Specification"] --> Plan["Planning"]
    end
    subgraph Build["BUILD"]
        Impl["Implementation"] --> UI["Interfaces"]
    end
    subgraph Check["CHECK RELEVANT RISKS"]
        Review["Review"]
        Sec["Security"]
        Perf["Performance"]
    end
    subgraph Prove["ASSESS EVIDENCE"]
        Verify["Verification"] --> Evals["Evals"]
        Evals --> Outcome["Outcome validation"]
    end
    subgraph Operate["DELIVER AND OBSERVE"]
        Delivery["Delivery"] --> Ops["Operations"]
    end
    Route --> Spec
    Route -->|"Enter at the stage needed"| Impl
    Route -->|"Incident"| Ops
    Plan --> Impl
    UI --> Review
    UI --> Sec
    UI --> Perf
    Review --> Verify
    Sec --> Verify
    Perf --> Verify
    Outcome --> Decision{"Criteria met and evidence current?"}
    Decision -->|"Yes, with release approval"| Delivery
    Decision -->|"No"| Gap["Classify defect or missing evidence"]
    Gap --> Route
    Ops --> Feedback["Observed outcomes and failure traces"]
    Feedback --> Live["Outcome validation against release ID and observation window"]
    Live -->|"Missing evidence"| Ops
    Live -->|"Confirmed gap"| Improve["Improvement"]
    Live -->|"Target met"| Done["Record outcome and stop"]
    Improve -->|"Bounded candidate"| Route
    Context["Context: scoped retrieval and evidence identity"] -.-> Define
    Context -.-> Build
    Context -.-> Check
    Context -.-> Prove
    Context -.-> Operate
```

| Stage | Skills | Evidence passed forward |
|---|---|---|
| Define | specification, planning | Behavior contract, acceptance examples, runnable increments |
| Build | implementation, interfaces | Patch, consumer behavior, relevant regression checks |
| Check | review, security, performance | Findings, boundary checks, comparable measurements |
| Assess | verification, evals, outcome-validation | Property scope, trial results, acceptance decision |
| Deliver and learn | delivery, operations, improvement | Release identity, observed effects, bounded improvement record |

**Routing** chooses the next decision. **Context** supplies relevant sources and preserves evidence identity across every stage. The improvement skill can also be invoked before release to optimize a prompt, skill, or retrieval policy.

Evidence travels with the artifact: requirement ID → implementation revision → case/grader identity → run/trace → observed state → acceptance decision. A pre-release recommendation and a validated production outcome are different decisions. Deployment remains within authorized scope.

See the [complete architecture and handoff contracts](docs/ARCHITECTURE.md) and [examples for all 20 skills](docs/EXAMPLES.md).

## Evaluation-driven improvement

Use hill climbing to improve the **workflow configuration**, not to weaken its success criteria. This is a bounded form of recursive workflow improvement; it does not modify model weights or establish open-ended autonomous self-improvement.

```mermaid
flowchart TD
    Base["Freeze baseline, outcome, graders and budgets"] --> Hyp["Choose one evidence-backed hypothesis"]
    Hyp --> Candidate["Create isolated candidate"]
    Candidate --> Dev["Run matched development trials"]
    Dev --> Gate{"Complete evidence and hard gates pass?"}
    Gate -->|No| Reject["Reject candidate; retain incumbent"]
    Gate -->|Yes| Better{"Declared objective improves without quality loss?"}
    Better -->|No| Reject
    Better -->|Yes| Keep["Keep candidate as development incumbent"]
    Reject --> Stop{"Target, budget or stall limit reached?"}
    Keep --> Stop
    Stop -->|No| Hyp
    Stop -->|Yes| Final["Evaluate selected candidate on protected final set"]
    Final --> Decision["Accept, reject or report insufficient evidence"]
    Protected["Protected policy, graders and final cases"] -.-> Gate
    Protected -.-> Final
```

The improvement skill connects context/performance diagnosis, candidate implementation, verification, evals, and outcome validation. The [promotion gate](software-factory-improvement/references/promotion-contract.md) implements a small part of this design. It checks matched evaluation identities, complete trials, zero candidate critical failures, quality preservation, and a minimum gain. Its positive result is **eligible for final evaluation**, not permission to deploy.

It trusts supplied measurements and does not enforce statistical significance, filesystem isolation, or continuous scheduling. Those require an external runner and protected evidence store. Keep the candidate away from its grader, final cases, and promotion credentials.

Stop when the target is reached, the budget is exhausted, or progress stalls. Fixed acceptance criteria and protected final evaluations keep the target stable; selective context and deterministic checks reduce avoidable work. Token savings remain a hypothesis until measured.

## Practical examples

Each example selects a path through the lifecycle. See [20 skill-specific prompts and expected outputs](docs/EXAMPLES.md).

**A refund timed out after submission**

```text
Use software-factory-operations to reconcile the actual payment state before
retrying. Use software-factory-implementation for a bounded fix, verification
for the refund invariant, and evals for duplicate, stale-approval, and timeout
cases. Use outcome-validation to assess the resulting durable state.
```

**A feature spans an API and a UI**

```text
Use software-factory-planning to split this change into runnable increments.
Use software-factory-interfaces for compatibility and user-visible error
states. Implement the requested behavior and record the checks actually run.
```

**A skill uses too much context**

```text
Use software-factory-context and software-factory-improvement. Freeze a
baseline and evaluation plan, then test one retrieval change at a time.
Preserve acceptance quality, retain failed trials, and stop at the declared
attempt and token budgets. Do not deploy a candidate automatically.
```

## What is tested

Run the dependency-free checks from the repository root:

```bash
python scripts/validate.py
python -m unittest discover -s tests -v
python -m unittest discover -s benchmark -p "test_*.py" -v
```

| Evidence | Status |
|---|---|
| Catalog, metadata, standalone reference checks | Executed locally |
| Installer, packaging, promotion-gate, and autonomy-gate tests | Executed locally; see [validation record](docs/VALIDATION.md) |
| Existing benchmark harness tests | Executed locally; 9 passed |
| Cross-platform repository CI | Windows/Linux × Python 3.10/3.12 passed for the 20-skill catalog; [recorded run](https://github.com/bijit-ghosh/Agent-Skills/actions/runs/52517557402). See the badge for current status. |
| Astra / Opus model benchmark | Historical preflight blocked; 0 inference calls |
| Five project skills in Claude Code | Four met more criteria than a no-skill baseline; little difference for decision-boundaries. Small self-written test; [results and limits](evals/project-skills/README.md) |
| All 20 skills in Claude Code | Right skill loaded for 49 of 60 unseen delivery requests, up from 14; delivery answers met 171 of 171 criteria against 149 without skills. Small self-written test; [results and limits](evals/collection/README.md) |
| Lower token use, production effectiveness, or superiority over another collection | Not established |

The benchmark's `full` condition means the **verification, evals, and outcome-validation subset**; lifecycle coverage is tracked separately in [22 designed scenarios](evals/README.md). Its 10 public synthetic cases are a smoke benchmark, not a protected final set. See [protocol and recorded results](benchmark/README.md).

## Ownership, reference, and contributions

The assurance foundation comes from my article, [Formally Verified, Still Unsafe: Specification Gaps and Residual Risk in Agentic Software](https://medium.com/@bijit211987/formally-verified-still-unsafe-specification-gaps-and-residual-risk-in-agentic-software-998c436ccf6a).

This is Bijit Ghosh's independently maintained project, distributed under the [MIT license](LICENSE). 

Read the [ownership and provenance statement](docs/PROVENANCE.md), [reference review and scope mapping](docs/REFERENCE-REVIEW.md), and [contribution guide](CONTRIBUTING.md). The review identifies concrete improvements and remaining gaps; it does not claim unmeasured superiority.



