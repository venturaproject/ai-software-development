# Adopting AI development tools in a team

Adoption is an engineering change, not a seat-purchase exercise. The goal is better software outcomes under acceptable risk—not maximizing AI usage.

## A 30-day pilot

### Week 1 — Understand the work and set boundaries

- Map one workflow (for example: a low-risk bug fix from issue to pull request).
- Establish a baseline: completion time, review/rework, defects, and current tools.
- Agree on approved tools, data classes, provider settings, and prohibited inputs.
- Define a named human owner, stop conditions, and escalation path.

### Week 2 — Choose a bounded use case

- Select tasks with clear acceptance criteria and reliable checks.
- Start with read-only explanation or a small reversible code change.
- Keep secrets and production access unavailable to agents.
- Document model/harness versions, permissions, and team instructions.

### Week 3 — Run and inspect

- Use the same task criteria for AI-assisted and baseline work where feasible.
- Review every change; record failures, false starts, and manual corrections.
- Track quality, throughput, total cost, and developer experience.
- Pause immediately for unexpected access, data handling, or side effects.

### Week 4 — Decide based on evidence

- Compare outcomes to the baseline and state uncertainty.
- Continue, narrow, change, or stop the pilot; do not scale just because usage is high.
- Share findings and revise policies, tests, instructions, or workflow gates.
- Assign owners for tool updates, incidents, and periodic reassessment.

## Minimum operating policy

Before broad use, document:

- **Data:** what may be sent to each tool/provider; retention, training, residency, and deletion settings.
- **Credentials:** how secrets are kept out of prompts, logs, artifacts, and agent-accessible shells.
- **Permissions:** least-privilege filesystem, network, repository, and command access.
- **Review:** which changes need peer/security/domain review and who is accountable.
- **Verification:** mandatory tests and quality gates; how to handle unavailable checks.
- **Supply chain:** approved models, harnesses, plugins, skills, MCP servers, extensions, and update process.
- **Incidents:** how to stop a run, revoke access, preserve evidence, report harm, and recover.
- **Transparency:** how AI use is documented when it matters to maintainers or users.

Adjust the policy to local law, contracts, data sensitivity, and organizational security requirements; this guide is not legal advice.

## Measure the whole system

Track a small, stable set of measures:

- Accepted changes meeting criteria; regressions and escaped defects.
- Lead time, blocked time, and task completion rate by task class.
- Human review and rework time.
- Model, infrastructure, and operational cost.
- Reliability, variance, and failure recovery.
- Developer experience and effects on onboarding/learning.
- Security/privacy incidents and near misses.

Avoid individual productivity surveillance and vanity metrics such as generated lines of code. Use team-level data transparently and pair quantitative measures with qualitative feedback.

## Decision gate

Scale only when the pilot shows a repeatable net benefit, risks are controlled, reviewers can handle the output, and a rollback path exists. Reassess after significant changes to the model, harness, data policy, or workflow.

Related: [AI software factory](concepts/ai-software-factory.md) · [Evaluation framework](EVALUATION.md) · [Tooler case study](case-studies/tooler-ai-factory.md)
