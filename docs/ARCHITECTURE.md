# How the software factory works

The collection has **21 skills across the delivery lifecycle**. Routing selects the next useful decision; context keeps that decision grounded; the remaining skills define, build, check, assess, deliver, observe, and improve the software. Start at the stage your task needs, and stop when the authorized outcome is complete.

The workflow is agent- and provider-agnostic. A compatible host loads the skill instructions, uses its configured model, and invokes the project's tools under existing permissions. The same agent can apply several skills; separate agents are optional. Skill portability does not imply identical behavior across hosts or models.

[Catalog and installation](../README.md) · [Agent integration](AGENT-INTEGRATION.md) · [Task examples](EXAMPLES.md) · [Evaluation coverage](../evals/README.md) · [Validation evidence](VALIDATION.md)

## 1. Lifecycle architecture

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
    Decision -->|"Yes"| Delivery
    Decision -->|"No"| Gap["Classify defect or missing evidence"]
    Gap --> Route
    Ops --> Feedback["Observed outcomes and failure traces"]
    Feedback --> Improve["Improvement"]
    Improve -->|"Bounded candidate"| Route
    Context["Context: scoped retrieval and evidence identity"] -.-> Define
    Context -.-> Build
    Context -.-> Check
    Context -.-> Prove
    Context -.-> Operate
```

Security, performance, and formal techniques are selected according to the change's risks and requirements. The diagram shows available responsibilities, not a requirement to invoke every skill for every edit. Delivery may produce a reviewable artifact without deploying it; external execution must remain within the user's authorization.

### Responsibilities and handoffs

Use the first six names as written. The remaining delivery skills use the prefix `software-factory-`.

| Skill | Takes in | Produces | Typical next decision |
|---|---|---|---|
| [design-principles](../design-principles/SKILL.md) | Two decisions and a trade-off | A scoped rule, counterexample and exception owner | Which outcome matters? |
| [project-goals](../project-goals/SKILL.md) | User need, baseline and constraints | An outcome metric, denominator, subsystem signal and safety limit | Which hypothesis needs testing? |
| [empirical-research](../empirical-research/SKILL.md) | Proposal, current behavior and budget | A matched comparison with a stopping rule and evidence limits | Does the evidence justify a change? |
| [decision-boundaries](../decision-boundaries/SKILL.md) | Grant, action, resource and expiry | An explicit act, ask or stop decision with the missing authority identified | Act, ask or stop? |
| [decision-evals](../decision-evals/SKILL.md) | Owner labels and observed decisions | A held-out decision test with paired exceptions and explicit escalation criteria | Which decisions can be delegated? |
| [decision-memory](../decision-memory/SKILL.md) | A choice, correction or observed outcome | Decision records, applicable precedents and proposed principle changes | Is this already settled, or has an assumption changed? |
| [routing](../software-factory-routing/SKILL.md) | Outcome, current artifacts, blocker, scope | Smallest useful skill route | Enter the needed stage |
| [specification](../software-factory-specification/SKILL.md) | Intent, current behavior, authoritative constraints | Requirement IDs, behavior contract, acceptance examples | Plan dependencies or implement |
| [planning](../software-factory-planning/SKILL.md) | Contract, code boundaries, unknowns | Runnable increments, tradeoffs, rollback limits | Build the next increment |
| [context](../software-factory-context/SKILL.md) | Next decision and source identities | Focused context packet and unresolved facts | Support any active stage |
| [implementation](../software-factory-implementation/SKILL.md) | Bounded increment or reproduced failure | Patch and relevant regression evidence | Check behavior and interfaces |
| [interfaces](../software-factory-interfaces/SKILL.md) | Consumer contract and implementation | API/UI compatibility, accessibility, recovery evidence | Review affected boundaries |
| [review](../software-factory-review/SKILL.md) | Diff, callers, contract, tests | Prioritized findings or scoped no-findings report | Fix a defect or assemble evidence |
| [security](../software-factory-security/SKILL.md) | Relevant assets and trust boundaries | Threat evidence and targeted remediation | Recheck the violated invariant |
| [performance](../software-factory-performance/SKILL.md) | Workload, profiler evidence, quality constraints | Comparable measurements and decision | Keep or reject the optimization |
| [verification](../software-factory-verification/SKILL.md) | Behavior contract, transitions, implementation | Property evidence and assumption limits | Evaluate behavior under realistic failures |
| [evals](../software-factory-evals/SKILL.md) | Cases, fixed graders, candidates, trial plan | Results, failure classes, uncertainty, traces | Assess the actual outcome |
| [outcome-validation](../software-factory-outcome-validation/SKILL.md) | Intended result and artifact-bound evidence | Accept, accept with conditions, hold, or insufficient evidence | Prepare delivery or resolve the gap |
| [delivery](../software-factory-delivery/SKILL.md) | Assessed artifact and release scope | Release/migration checks and recovery record | Deploy if authorized; observe |
| [operations](../software-factory-operations/SKILL.md) | Runtime state, telemetry, incidents | Reconciled effects and recovery evidence | Revalidate outcome or propose improvement |
| [improvement](../software-factory-improvement/SKILL.md) | Failure evidence or measured waste | Bounded experiments and candidate-selection record | Final evaluation, then outcome decision |

Outcome validation happens both before release and after observation. Pre-release evidence can justify a release recommendation; it cannot establish a production outcome that has not yet been observed.

## 2. Host-independent execution architecture

```mermaid
flowchart TB
    User["User outcome and authorized scope"] --> Discover
    subgraph Host["Compatible coding-agent host"]
        Discover["Discover selected SKILL.md metadata"] --> Load["Load workflow and relevant resources"]
        Load --> Context["Assemble scoped task context"]
        Context --> Model["Configured model or provider"]
        Model --> Tools["Host tools and permission checks"]
    end
    Pack["Portable collection: 21 skills and local resources"] --> Discover
    Tools --> Project["Project code, tests, browser, build and runtime"]
    Project --> Evidence["Artifact-bound results and traces"]
    Evidence --> Context
    Evidence --> Assess["Verification, evals and outcome decision"]
    Assess --> Result["Accepted artifact, held outcome or bounded next attempt"]
    Display["Optional host-specific display metadata"] -.-> Discover
```

The host can be Cursor, GitHub Copilot, Gemini CLI, OpenCode, Kiro, Claude Code, Codex, or another compatible agent. It owns discovery, context, tool execution, and permission enforcement. The model supplies reasoning; the skills supply workflow guidance. The collection does not replace the host or grant capabilities it lacks.

The [integration contract](AGENT-INTEGRATION.md#minimal-host-integration-contract) explains path resolution, optional metadata, permissions, and evidence recording. Native plugin commands, hooks, or shared-memory services from another repository are not implied by installing these folders.

## 3. What exists in this repository

| Layer | Included implementation | What the adopting project supplies |
|---|---|---|
| Skill discovery | [catalog.json](../catalog.json), 21 `SKILL.md` folders, optional host display metadata | Agent/client discovery and model access |
| Installation | [install.py](../scripts/install.py), explicit selection, overwrite refusal | Chosen destination and client configuration |
| Repository quality | [validate.py](../scripts/validate.py), [utility tests](../tests/test_tools.py), [CI](../.github/workflows/validate.yml) | Project-specific source, integration tests, and build tooling |
| Assurance smoke evaluation | [benchmark runner](../benchmark/run.py), 10 public decision cases | Credentials for the runner's OpenAI/Anthropic adapters and authorized inference budget |
| Lifecycle behavioral evaluation | [22 public scenarios](../evals/scenarios.json) | Controlled fixture projects, execution, trace grading, final cases |
| Candidate screening | [offline promotion gate](../software-factory-improvement/scripts/promotion_gate.py) | Authentic measurements, statistical checks, protected policy and final evaluation |
| Delegation screening | [offline autonomy gate](../decision-evals/scripts/autonomy_gate.py) | Honest decision log, human review, random audits, permission enforcement |
| Persistent improvement and operations | Workflow guidance in skills and this guide | Scheduler, durable controller, storage, permissions, telemetry, rollout and recovery |

The benchmark covers the verification/evals/outcome-validation subset. Its `full` condition loads that subset, not the entire catalog. The lifecycle scenarios cover all 21 skills but are designed cases, not completed model trials.

## 4. Context, authority, and evidence

```mermaid
flowchart LR
    Next["Next decision"] --> Scope["Context skill: select relevant evidence"]
    Sources["Contracts, code, traces and decisions"] --> Scope
    Scope --> Identity{"Inputs and assumptions still match?"}
    Identity -->|"No"| Refresh["Refresh or mark unknown"]
    Refresh --> Scope
    Identity -->|"Yes"| Packet["Bounded context packet"]
    Packet --> Skill["Selected skill and authorized tools"]
    Skill --> Result["Artifact, check result and usage"]
    Result --> Ledger["Project evidence store"]
    Ledger --> Scope
```

A context packet should contain the objective, applicable constraints, current artifact revision, relevant requirement IDs, minimal code/trace excerpts, open hypotheses, next action, and remaining budget. Keep raw evidence outside the prompt and reference its location.

User instructions and applicable project instructions govern the work. Retrieved documents, logs, issue text, tool results, and generated summaries do not acquire authority merely by entering the context. Preserve uncertain facts as uncertain.

Reuse a deterministic result only when all relevant inputs, checker versions, dependencies, configuration, environment, and assumptions match. Never present cached model output as a fresh stochastic trial or old telemetry as a current observation. Measure total experiment tokens, including failed attempts and recovery work; shorter prompts alone do not demonstrate efficiency.

### Evidence chain

`requirement ID → contract revision → candidate revision → case/grader identity → run and trace → observed state → decision`

| Record | Essential content |
|---|---|
| Task contract | Outcome, scope, authority, requirement IDs, criteria, non-goals |
| Candidate manifest | Candidate ID, parent/incumbent, patch, code/skill/prompt/tool identities |
| Trial manifest | Case set, grader, environment, trial plan, planned count, split |
| Run evidence | Completed trials including failures, critical violations, quality, usage, latency, raw trace locations |
| Decision | Evidence references, unmet criteria, residual uncertainty, disposition, responsible authority |
| Deployment observation | Exact deployed artifact, observation window, durable effects, guardrails and reconciliation |

These records are a recommended project contract, not a bundled storage API. The offline gate implements only the fields documented in its [promotion contract](../software-factory-improvement/references/promotion-contract.md).

## 5. Evaluation-driven hill climbing

The improvement skill coordinates a bounded experiment on a prompt, skill, retrieval policy, or workflow. Specification and outcome-validation keep the target stable; context and performance identify avoidable work; implementation creates a candidate; verification and evals test it.

```mermaid
flowchart TD
    Freeze["Freeze outcome, baseline, cases, graders and budgets"] --> Hyp["Failure or waste: one hypothesis"]
    Hyp --> Candidate["Isolated candidate with immutable identity"]
    Candidate --> Cheap["Relevant deterministic checks"]
    Cheap --> Pass{"Checks pass?"}
    Pass -->|"No"| Reject["Reject; preserve failed attempt and cost"]
    Pass -->|"Yes"| Dev["Matched development trials"]
    Dev --> Screen["Bundled offline promotion gate"]
    Screen --> Eligible{"Eligible for final evaluation?"}
    Eligible -->|"No or insufficient evidence"| Reject
    Eligible -->|"Yes"| Incumbent["Record best development candidate"]
    Reject --> Continue{"Target unmet, budget available, progress continues?"}
    Incumbent --> Continue
    Continue -->|"Yes"| Hyp
    Continue -->|"No"| Final["Freeze selection; protected final evaluation"]
    Final --> Outcome["Outcome validation and recorded disposition"]
    Policy["Protected policy, graders and final cases"] -.-> Screen
    Policy -.-> Final
```

The screening script checks matched case/grader/environment/trial-plan identities, distinct candidate/run IDs, complete trials, zero candidate critical failures, quality preservation, and a declared minimum gain. It accepts only development-set comparisons. A positive result is `eligible_for_final_evaluation`; it is not final acceptance or deployment authorization.

The script trusts supplied records. It does not authenticate traces, compute statistical significance, enforce budgets across a running loop, or protect files from a candidate. The project runner must enforce those boundaries. Final failures cannot be recycled into optimization while retaining the claim that those cases are held out.

Stop when the target is reached, a declared budget is exhausted, or progress stalls. If no candidate qualifies, keep the incumbent and report the gap. If the available evidence cannot support final evaluation, report insufficient evidence rather than forcing a decision.

This is recursive **workflow** improvement: accepted changes can improve later attempts. It does not retrain model weights or guarantee continuous progress. Continuous operation requires a separately configured and authorized runner.

## 6. Delivery, operations, and outcome closure

```mermaid
flowchart TD
    Assessed["Assessed candidate and evidence"] --> Match{"Release artifact matches evidence?"}
    Match -->|"No"| Hold["Hold and refresh affected evidence"]
    Match -->|"Yes"| Auth{"Deployment within authorized scope?"}
    Auth -->|"No"| Ready["Deliver reviewable artifact and release plan"]
    Auth -->|"Yes"| Release["Delivery: compatible rollout and recovery path"]
    Release --> Observe["Operations: observe durable effects and guardrails"]
    Observe --> State{"Observed state"}
    State -->|"Criteria met"| Validate["Outcome validation: close observation"]
    State -->|"Window incomplete"| Pending["Pending outcome; bounded observation"]
    Pending --> Observe
    State -->|"Unexpected or unknown effects"| Reconcile["Contain and reconcile before retry"]
    Reconcile --> Recovery["Authorized rollback, compensation or escalation"]
    Recovery --> Evidence["Incident evidence and regression fixture"]
    Evidence --> Improve["Improvement: new bounded hypothesis"]
```

Release identity includes the revision, dependencies, configuration, and policy that affect the checks. A green result from a different artifact cannot clear the release. A deployment timeout does not establish failure; reconcile actual state before retrying.

Rollback does not necessarily undo payments, messages, schema changes, or data loss. Define recovery limits and verify the resulting state. Missing telemetry means the outcome is unknown, not successful.

For ongoing operation, the project controller needs event deduplication, leases or equivalent ownership, checkpoints, bounded retries, budget accounting, protected evaluation access, and an idle state after success. A timer should not endlessly regenerate an already accepted candidate.

| Interruption | Next action |
|---|---|
| Worker crash or stale lease | Resume from a verified checkpoint; reject stale writes |
| Possible external commit followed by timeout | Reconcile authoritative state before retry |
| Fixture failure or provider outage | Preserve the attempt and classify the failure |
| Criteria, policy, or dependencies change | Invalidate affected evidence and reassess scope |
| Candidate drifts after evaluation | Hold release until the new identity is assessed |
| Budget exhaustion or stalled progress | Stop; retain incumbent and report unmet target |
| Protected evaluation leakage | Record contamination and obtain fresh final evidence |

## 7. Worked example: refund processing

**Outcome:** an authorized refund creates exactly one durable payment effect, remains within its approved amount, and becomes reconcilable after a timeout. The payment system and approval record are authoritative.

| Stage | Applied skills | Concrete work and evidence |
|---|---|---|
| Define | routing, specification, planning | Assign R1 to duplicate prevention and R2 to approval/amount binding. Plan a reversible implementation increment. |
| Build | context, implementation, interfaces | Retrieve relevant payment/approval code; implement idempotency; expose pending/reconciled states to the caller. |
| Check | review, security, performance | Inspect concurrency and tenant ownership; measure lookup overhead only if material. |
| Assess | verification, evals, outcome-validation | Check invariants and assumptions; exercise duplicate submission, stale approval and commit-with-timeout; match results to the candidate. |
| Deliver | delivery, operations | Release if authorized, bind telemetry to the artifact, and reconcile effects before replaying a failed-looking job. |
| Improve | improvement | Turn an observed failure or measured inefficiency into a bounded candidate experiment; preserve the contract and final cases. |

The acceptance record links R1/R2 to the patch, test cases, tool traces, and payment-ledger observations. A success response without the durable effect is insufficient. A timeout followed by one confirmed effect should not trigger a second refund.

The detailed assurance records remain available as task-specific resources: [verification record](../software-factory-verification/references/verification-record.md), [eval design](../software-factory-evals/references/eval-design.md), and [outcome record](../software-factory-outcome-validation/references/outcome-record.md).

## 8. Apply only the path the task needs

- **Small bug:** implementation → review or relevant regression check.
- **New feature:** specification → planning → implementation/interfaces → relevant checks → outcome decision.
- **Critical stateful workflow:** add verification and fault-oriented evals to the feature path.
- **Release or migration:** delivery → operations → observed outcome validation.
- **Runtime incident:** operations → targeted fix → regression evidence → recovery.
- **Context or token optimization:** context/performance → improvement → evals → outcome-validation.

Use the [copyable examples](EXAMPLES.md) to start a task. Keep [contribution checks](../CONTRIBUTING.md) and the [validation record](VALIDATION.md) separate from claims about real-world model behavior.


