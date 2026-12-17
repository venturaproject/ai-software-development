# Agent harness

An **agent harness** is the surrounding software and configuration that lets a model operate as an agent. The model is only one part: a harness can provide tools, instructions, context, permissions, memory, execution loops, user approvals, logging, and evaluation.

The term is used in different ways. Some teams mean the runtime and control loop; others include the repository-level setup (such as instructions, skills, hooks, and tool configuration). State which meaning you intend when comparing systems.

## Why developers should care

- Reliability and safety depend on the harness as well as model quality.
- Teams need reproducible, reviewable configuration across machines and agent clients.
- Tool permissions, approval gates, and logs determine what an agent can actually do.

## Related reading

- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [OpenAI: Agents documentation](https://platform.openai.com/docs/guides/agents)
- [Microsoft Agent Package Manager](https://github.com/microsoft/apm)

## Questions to ask

What tools can the agent call? Which actions require approval? How is configuration versioned? Can a run be reproduced and evaluated?
