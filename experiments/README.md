# Community experiments

The most useful differentiator for this project is evidence from real software work. This folder is for small, reproducible evaluations—not product rankings based on demos.

## Principles

- Pick a task with explicit acceptance criteria and permission to share the repository/context.
- Compare agents on the same task snapshot, environment, tools, and resource limits.
- Pin exact model, harness, dependencies, and configuration.
- Report all attempts, failures, retries, cost, latency, and human review effort.
- Protect secrets and private code; use a sandbox for agents with command or network access.
- Have another person review the method and result before publishing.

## Start a comparison

1. Copy [`../templates/experiment-report.md`](../templates/experiment-report.md).
2. Describe the task and why it represents a useful engineering workflow.
3. Freeze and identify the task/repository version.
4. Define success before running agents. Include hidden tests or human review when appropriate.
5. Run the same protocol and budgets for every configuration.
6. Publish raw results only when safe and permitted; link code/configuration needed to reproduce.
7. Record limitations. Do not rank tools based on one task.

## Suggested starter tasks

- Find and fix a seeded, documented bug with a regression test.
- Add a test for a specified edge case without changing implementation.
- Review a patch for a known authorization or validation flaw.
- Make a narrowly scoped documentation change and check links/examples.
- Explain a failing CI job and propose a minimal fix.

Never test against repositories or data without permission.
