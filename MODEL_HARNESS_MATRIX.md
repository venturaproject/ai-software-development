# Model and harness evaluation matrix

This page is a **method and tracking index**, not a leaderboard. Product features, models, prices, and access change frequently. A row is not a recommendation unless it includes a dated, reproducible evaluation.

> **Repository-specific tests:** No standardized cross-model/harness evaluation is published in this repository yet. The discovery links below help find current releases; verify current documentation before use.

## What belongs in a comparison

Always identify the complete configuration:

`model + exact version + harness/version + tools + instructions/context + environment + budget + task set + evaluation date`

Changing the harness, context, retry policy, or tool permissions can change the result even when the model stays the same.

## Candidate configurations

| Candidate | Primary release/docs | Evaluation status in this repo | Notes |
|---|---|---|---|
| OpenCode + selected provider/model | [OpenCode releases](https://github.com/anomalyco/opencode/releases) | Not evaluated as a comparable matrix row | Record provider, exact model ID, permissions, and config. |
| OpenAI Codex CLI + selected model | [Codex CLI releases](https://github.com/openai/codex/releases) | Not evaluated as a comparable matrix row | Separate stable/prerelease versions; pin model and sandbox settings. |
| Gemini CLI + selected model | [Gemini CLI releases](https://github.com/google-gemini/gemini-cli/releases) | Not evaluated as a comparable matrix row | Separate stable/nightly versions; pin model and approval settings. |
| Cline + selected provider/model | [Cline releases](https://github.com/cline/cline/releases) | Not evaluated as a comparable matrix row | Record extensions, MCP servers, and tool approvals. |
| OpenHands + selected provider/model | [OpenHands releases](https://github.com/All-Hands-AI/OpenHands/releases) | Not evaluated as a comparable matrix row | Record runtime/container and task harness. |
| Aider + selected provider/model | [Aider releases](https://github.com/Aider-AI/aider/releases) | Not evaluated as a comparable matrix row | Record edit format, repository map, and benchmark settings. |
| Tooler AI Factory + selected adapters/models | [Tooler releases](https://github.com/venturaproject/tooler/releases) | First-party workflow documented; independent evaluation not published here | Disclose shared ownership; see [case study](case-studies/tooler-ai-factory.md). |

This list is illustrative, not exhaustive. See the [watchlist](WATCHLIST.md) for additional projects. Model providers and release pages are tracked separately because “model + harness” compatibility is not evidence of equivalent performance.

## Model metadata to capture

- Provider, exact model identifier/version, release date, and access tier.
- Context/input/output limits and supported modalities from current docs.
- Price basis and date checked; note cached/batch/tool charges where relevant.
- Data handling, retention, training, region, and enterprise controls.
- Deprecation schedule, rate limits, and fallback behavior.
- Relevant independent benchmark results, with dataset version and test date.

## Harness metadata to capture

- Exact release/commit, operating environment, and install provenance.
- Tool list and permissions: read/write, shell, network, MCP, secrets, approvals.
- Context sources, repository instructions, skills/plugins, and memory behavior.
- Sandbox boundaries and what credentials/environment variables are inherited.
- Retry, timeout, parallelism, token, and spend limits.
- Logging, auditability, reproducibility, and human review gates.

## Task-level result

For each task, report at minimum: completion against acceptance criteria, tests, regressions, human review/rework, latency, total cost, failures, and number of attempts. Follow [`BENCHMARKS.md`](BENCHMARKS.md) and use the [experiment template](templates/experiment-report.md).

## Status vocabulary

- **Discovery only:** release/docs link collected; no local testing.
- **Smoke-tested:** basic command or setup confirmed; no quality conclusion.
- **Evaluated:** task set and protocol documented; result may still be narrow.
- **Repeated:** multiple tasks/runs and configurations, with failures and variability reported.
- **Independently reviewed:** another person has checked the method and result.

Never label a model or harness “best” from discovery links or a single smoke test.
