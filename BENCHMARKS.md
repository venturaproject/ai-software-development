# Coding-agent benchmarks and performance tests

There is no single benchmark that captures “best coding agent.” Scores depend on the task set, harness, model version, tools, budget, scaffolding, pass criteria, and whether tasks or solutions have leaked into training data.

## Benchmark discovery

- [SWE-bench](https://www.swebench.com/) — issue resolution against real software repositories; inspect the specific split and evaluation setup.
- [SWE-bench Verified](https://www.swebench.com/verified.html) — a human-filtered subset. “Verified” does not mean representative of every engineering task or immune to contamination.
- [SWE-bench Pro](https://scale.com/leaderboard) — benchmark and leaderboard information; inspect its task and scoring definition.
- [Terminal-Bench](https://www.tbench.ai/) — tasks performed in terminal environments; check the current version and agent setup.
- [LiveBench](https://livebench.ai/) — frequently refreshed model evaluation; it is broader than software engineering, so use the relevant coding categories.
- [Artificial Analysis: Coding Agents](https://artificialanalysis.ai/agents/coding-agents) — comparative coding-agent information; inspect methodology, test date, and cost/runtime assumptions.
- [Aider LLM leaderboard](https://aider.chat/docs/leaderboards/) — coding benchmark results associated with Aider; understand the benchmark's task and edit format.
- [METR time-horizon research](https://metr.org/) — research on task length and agent capabilities; not a direct replacement for repository-level coding evaluations.

Links are discovery starting points; this repository does not certify their current status, ranking, or comparability. Always check the linked source for the latest benchmark release and methodology.

## How to read a leaderboard

Before comparing scores, establish:

- Is the unit a **model**, **agent harness**, or complete product? Are versions pinned?
- Are tools, prompts, retries, token budgets, parallelism, and human interventions reported?
- Is the benchmark private or public, and could tasks or solutions be contaminated?
- What counts as success: tests passing, issue resolved, patch accepted, or a judge model's score?
- Are cost, latency, failures, and variance reported alongside pass rate?
- Is the result independently replicated on a representative, held-out set?

Never compare percentages across different benchmarks as though they shared one scale.

## Build a team-specific evaluation

Create a small, private set of representative tasks from your actual stack:

1. Select bounded issues with known acceptance criteria and permission to use their data.
2. Freeze task snapshots, dependencies, tests, and an evaluation date.
3. Pin model, harness, tool configuration, prompts, budgets, and environment.
4. Run multiple trials where model variance matters; report failures and uncertainty.
5. Use hidden tests or human review to reduce reward hacking and test overfitting.
6. Measure success, regressions, review/rework time, latency, and total cost.
7. Re-run after model/harness upgrades and retain previous results for comparison.

Pair automated tests with human review. A passing test suite proves only that the checked properties passed.

## Example result record

```text
Run date:
Task set/version:
Model + exact version:
Harness + exact version:
Tools, permissions, and environment:
Budget / retries / parallelism:
Success definition:
Pass rate + uncertainty:
Regression / security findings:
Human review and rework:
Latency and total cost:
Known limitations:
```

See also [Evaluation framework](EVALUATION.md) and [Evals and observability](concepts/evals-and-observability.md).
