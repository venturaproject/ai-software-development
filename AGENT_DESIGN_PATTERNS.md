# Agent design patterns

An index of recurring design patterns for agentic systems, organized by the problem they address. Use it to find existing guidance and spot topics that may deserve a deeper concept page; it is not a recipe to combine every pattern into one system.

## Coverage key

- **Covered** — the repository has a directly relevant concept or practical guide.
- **Partial** — related guidance exists, but the pattern is not explained explicitly or in depth.
- **Gap** — no dedicated guidance yet.

## 1. Workflows — how tasks are completed

| Pattern | What it does | Coverage |
|---|---|---|
| Intent Router | Routes a request to a suitable workflow, agent, or model. | **Partial** — [inference and model routing](concepts/inference-and-routing.md) covers model routing, not intent routing in general. |
| Prompt Chain | Passes the output of one model step to the next. | **Partial** — [agentic SDLC](concepts/agentic-sdlc.md) covers staged workflows; prompt-chain tradeoffs are not covered directly. |
| Parallel Workers | Splits independent work across concurrent workers. | **Covered** — [multi-agent systems](concepts/multi-agent-systems.md). |
| Plan and Execute | Produces a plan, then carries out and checks its steps. | **Partial** — related workflow and orchestration guidance is in [agentic SDLC](concepts/agentic-sdlc.md) and [multi-agent systems](concepts/multi-agent-systems.md). |
| Formalize Then Solve | Converts a natural-language request into a structured specification before acting. | **Covered** — [spec-driven development](concepts/spec-driven-development.md). |

## 2. Tools — how agents act

| Pattern | What it does | Coverage |
|---|---|---|
| Text to SQL | Translates a natural-language question into a constrained database query. | **Gap** — needs guidance on query validation, read-only access, and data leakage. |
| Code Mode | Gives an agent a computational or code-execution environment. | **Partial** — [coding agents](concepts/coding-agents.md), [agent harness](concepts/agent-harness.md), and [security hardening](SECURITY_HARDENING.md) cover adjacent concerns. |
| Tool Search | Finds an appropriate tool from a larger catalog. | **Partial** — [tool calling and MCP](concepts/tool-calling-and-mcp.md) covers tools and interfaces, not discovery and selection in depth. |
| Computer Use | Lets an agent interact with a graphical interface. | **Covered** — [computer use](concepts/computer-use.md). |
| Migration Harness | Runs a controlled code or data migration with checks and rollback. | **Gap** — could connect agent workflows to migration safety and deterministic validation. |

## 3. Checks — how outputs are verified

| Pattern | What it does | Coverage |
|---|---|---|
| Judge Panel | Uses multiple evaluators or criteria to assess an output. | **Partial** — [evals and observability](concepts/evals-and-observability.md) and the [evaluation framework](EVALUATION.md) provide foundations, but not a judge-panel design. |
| Evaluator-Optimizer | Evaluates an initial result and iteratively improves it. | **Gap** — needs guidance on stopping criteria, correlated evaluator errors, and cost. |
| Finder and Refuter | Looks for supporting evidence and actively searches for counterevidence. | **Partial** — the [evaluation framework](EVALUATION.md) emphasizes evidence and limitations, but does not define this as a workflow pattern. |
| Test Generation | Produces tests to check software behavior. | **Covered** — [AI-assisted testing](concepts/ai-assisted-testing.md). |
| Reproduce First | Reproduces an issue before suggesting or applying a fix. | **Partial** — related reliability advice appears in [failure modes](FAILURE_MODES.md) and [AI-assisted testing](concepts/ai-assisted-testing.md). |

## 4. Knowledge — how agents retrieve and retain information

| Pattern | What it does | Coverage |
|---|---|---|
| Agentic RAG | Lets an agent decide when and how to retrieve information. | **Partial** — [retrieval-augmented generation](concepts/rag.md) covers retrieval foundations; agent-controlled retrieval needs more detail. |
| Knowledge Graph RAG | Uses entity relationships alongside document retrieval. | **Gap** — no dedicated explanation or evaluation guidance yet. |
| Wide Research | Splits broad research across parallel tasks and synthesizes the findings. | **Partial** — [multi-agent systems](concepts/multi-agent-systems.md) covers parallelism and coordination generally. |
| Long-Term Memory | Stores and retrieves useful information across sessions. | **Covered** — [agent memory](concepts/agent-memory.md). |
| Advisor Model | Uses a separate model or component to critique or advise another. | **Gap** — overlaps with evaluator patterns but needs distinct guidance on when the added model helps. |

## 5. People — how agents collaborate with humans

| Pattern | What it does | Coverage |
|---|---|---|
| Ambient Scribe | Captures and structures information from conversations. | **Gap** — any future guidance should address consent, privacy, retention, and transcription errors. |
| Handoffs | Transfers work, context, or control between agents and people. | **Partial** — [human-in-the-loop](concepts/human-in-the-loop.md) covers oversight and approvals, not handoff design in depth. |
| Socratic Tutor | Guides a person through questions instead of simply giving an answer. | **Gap** — an interaction pattern rather than a core coding-agent capability. |
| Negotiation Agent | Helps parties explore or resolve competing preferences. | **Gap** — domain-specific and potentially high impact; requires careful authority and accountability boundaries. |
| Approval Gateway | Requires human authorization before a consequential action. | **Covered** — [human-in-the-loop](concepts/human-in-the-loop.md) and [security hardening](SECURITY_HARDENING.md). |

## 6. Operations — how agents are constrained and run

| Pattern | What it does | Coverage |
|---|---|---|
| Tool Layer Rules | Enforces permissions and constraints at the tool boundary. | **Covered** — [security hardening](SECURITY_HARDENING.md) and [tool calling and MCP](concepts/tool-calling-and-mcp.md). |
| Injection Isolation | Treats untrusted content as data and limits its ability to influence privileged actions. | **Covered** — [agent security](concepts/agent-security.md) and [security hardening](SECURITY_HARDENING.md). |
| Policy Guardrail | Applies deterministic policy checks to actions or outputs. | **Covered** — [security hardening](SECURITY_HARDENING.md) covers external enforcement and validation. |
| Hypothesis Tree | Explores and compares alternative explanations or solution paths. | **Partial** — [failure modes](FAILURE_MODES.md) and the [evaluation framework](EVALUATION.md) provide related evidence and testing practices. |
| Scheduled Watch | Periodically checks a system or condition and starts a workflow when needed. | **Partial** — [automation](AUTOMATION.md) and the [watchlist](WATCHLIST.md) cover scheduling and monitoring separately. |

## Choosing patterns responsibly

1. Start with a deterministic workflow or a single agent; add patterns only to address an observed need.
2. Compare against a simpler baseline using representative tasks, quality, latency, cost, and review effort.
3. Keep authorization, isolation, and validation outside the model; see [security and hardening](SECURITY_HARDENING.md).
4. Define failure handling, stop conditions, and human ownership before expanding autonomy.
5. Treat pattern names as design vocabulary, not proof that a system is reliable or production-ready.

This index was informed by the [DEV Community article “30 AI Agent Design Patterns Every AI Engineer Should Know in 2026”](https://dev.to/dhivakar_g/30-ai-agent-design-patterns-every-ai-engineer-should-know-in-2026-2hi8). That article is a secondary overview; pattern names and groupings are not a canonical standard.
