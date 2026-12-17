# What to watch: models, harnesses, and releases

This is a set of **discovery links**, not a claim that every tool is the latest or best. Product names, model versions, access, and pricing change rapidly. Verify each item's dated release notes before writing a daily brief.

## Model and platform announcements

- [OpenAI News](https://openai.com/news/) — models, APIs, Codex, and product announcements.
- [Anthropic News](https://www.anthropic.com/news) — Claude models and developer products.
- [Google AI announcements](https://blog.google/technology/google-labs/) — Google AI product announcements; confirm the relevant post's scope.
- [Google DeepMind](https://deepmind.google/discover/blog/) — research and model announcements.
- [Microsoft Research Blog](https://www.microsoft.com/en-us/research/blog/) — research, including AI and software engineering.
- [Hugging Face Blog](https://huggingface.co/blog) — open models, libraries, and community releases.
- [GitHub Changelog](https://github.blog/changelog/) — Copilot and developer product updates.
- [Mistral AI News](https://mistral.ai/news/) — model and platform announcements.

## Agent harnesses and coding environments

| Project | Starting point | What to investigate |
|---|---|---|
| Tooler | [Repository](https://github.com/venturaproject/tooler) | First-party case study in this guide: inspect the opt-in AI Factory pilot, explicit human gates, adapters, and stated safety limitations. This project is maintained by the field-guide owner; not an independent recommendation. |
| OpenCode | [Repository](https://github.com/anomalyco/opencode) | Agent clients, providers, permissions, tools, and configuration. |
| OpenAI Codex CLI | [Repository](https://github.com/openai/codex) | Local coding-agent workflow, sandboxing, approvals, and release notes. |
| Gemini CLI | [Repository](https://github.com/google-gemini/gemini-cli) | Terminal agent capabilities, extensions, policy, and model support. |
| Cline | [Repository](https://github.com/cline/cline) | IDE agent actions, tool approval, MCP, and configuration. |
| Roo Code | [Repository](https://github.com/RooCodeInc/Roo-Code) | Agent modes, permissions, providers, and extensions. |
| OpenHands | [Repository](https://github.com/All-Hands-AI/OpenHands) | Open agent platform, runtime, task execution, and evaluation. |
| Goose | [Repository](https://github.com/block/goose) | Extensible local agent, recipes/extensions, and tool integrations. |
| Aider | [Repository](https://github.com/Aider-AI/aider) | Terminal pair programming, repository maps, model support, and benchmarks. |
| SWE-agent | [Repository](https://github.com/SWE-agent/SWE-agent) | Research-oriented agents for resolving software issues. |
| Continue | [Repository](https://github.com/continuedev/continue) | Open-source IDE/CLI assistance and configurable workflows. |

This is a representative discovery list, not an exhaustive catalog or recommendation. Add projects when there is a maintained primary repository, meaningful documentation, and a clear software-engineering use case. Compare equivalent versions and configurations.

## Release and model tracking workflow

For each new model or harness release, record:

1. Exact name, version, release date, provider, and primary release-note URL.
2. Availability: API, hosted product, local weights, license, regions, and access constraints.
3. Supported harness/tools and the exact tested configuration.
4. Independent benchmark results, if available, with run date and methodology.
5. Pricing, latency, context limits, privacy/data handling, and rate limits from current docs.
6. Limitations and practical migration impact; do not infer capability from model size or a launch demo.

## Suggested recurring checks

- Review GitHub releases for harnesses used by the team.
- Check provider changelogs for model deprecations and API changes.
- Re-run a small, version-controlled task suite before changing a production default.
- Keep dated snapshots in daily briefs; do not silently overwrite old comparisons.
