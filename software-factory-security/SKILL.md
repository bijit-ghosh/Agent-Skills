---
name: software-factory-security
description: "Use before answering whether code is safe, exploitable or leaks another user's data, and when code handles untrusted input, secrets, dependencies or permissions. Traces the risk, confirms it and verifies the fix."
---

# Software Factory Security

Follow untrusted input to a privileged effect.

## Workflow

1. Identify protected assets, actors, entry points, trust boundaries, and authorized security scope. Focus on threats exposed by the change or requested assessment.
2. Trace untrusted inputs through parsing, templates, shell/SQL execution, file paths, tool arguments, and model instructions. Retrieved text or a tool result must not grant execution authority.
3. Verify authentication and authorization separately, including object ownership, tenant boundaries, and denial paths. Test that a rejected request has no durable side effect.
4. Review secret handling, dependency provenance, permissions, and logging. Redact evidence without destroying reproducibility; use synthetic credentials and controlled fixtures.
5. Fix the boundary, not only the example payload. Add a regression test for the violated invariant and check a legitimate path still works. Avoid broad security rewrites unrelated to the demonstrated risk.
6. Report exploit conditions, affected scope, remediation, and remaining uncertainty. Do not perform destructive exploitation or scan unrelated targets. Existing task authorization does not imply permission to attack third-party systems.

## Deliverable

A scoped threat/evidence record and verified fixes where requested. A clean scanner result is one input, not a security guarantee.

