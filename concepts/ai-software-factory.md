# AI software factory

An **AI software factory** is an engineering operating model in which AI is integrated across the software delivery lifecycle—not just added as autocomplete in an editor. People define outcomes and constraints; AI-enabled tools assist with discovery, design, implementation, testing, review, documentation, and operations.

The term is not a single standard architecture or product. A useful factory is an adaptable set of workflows, platforms, quality gates, and feedback loops. It does **not** mean removing engineers or blindly generating code at scale.

## Example: delivering a customer export feature

1. **Intake:** A product request is converted into acceptance criteria; an engineer checks ambiguity, privacy, and authorization requirements.
2. **Plan:** A coding agent reads repository instructions and relevant code, then proposes a small implementation plan. A developer approves or edits it.
3. **Implement:** The agent changes code in an isolated branch or worktree. It uses approved tools and cannot access production credentials.
4. **Verify:** CI runs formatting, static checks, unit/integration tests, and security checks. The agent can help diagnose failures, but cannot mark its own work as approved.
5. **Review:** A human reviews the diff, test coverage, data handling, and maintainability. Sensitive changes require the appropriate specialist.
6. **Release and learn:** A normal deployment process uses staged rollout and monitoring. Feedback from incidents and reviews improves tests and repository instructions.

## Factory capabilities

- **Product and requirements:** summarize requests, identify missing acceptance criteria, trace work back to user outcomes.
- **Engineering context:** repository instructions, architecture docs, searchable code and documentation.
- **Execution:** coding agents, deterministic scripts, APIs, and isolated environments.
- **Quality system:** tests, linters, type checks, security scanning, code review, and task-specific evaluations.
- **Governance:** least-privilege access, approval gates, audit trails, data policies, and ownership.
- **Measurement:** lead time, change failure rate, escaped defects, review burden, and user outcomes—not lines of AI-generated code.

## A practical adoption path

Start with one bounded workflow, such as generating tests for a well-understood module. Establish a baseline, define a human-reviewed success measure, pilot with a small team, inspect failures, and expand only when outcomes improve without unacceptable risk.

## Common failure modes

- Optimizing for code volume or number of agent runs instead of quality and outcomes.
- Giving agents broad credentials or unreviewed production access.
- Treating generated tests as proof that requirements are correct.
- Scaling before repository context, CI, ownership, and rollback paths are dependable.
- Assuming one prompt or model works equally well across codebases and task types.

## Related concepts

[Agent harness](agent-harness.md) · [Coding agents](coding-agents.md) · [Evals and observability](evals-and-observability.md) · [Human-in-the-loop](human-in-the-loop.md) · [Agentic SDLC](agentic-sdlc.md)

## Concrete example

[Tooler's AI Factory pilot](../case-studies/tooler-ai-factory.md) documents a human-supervised, gated GitHub issue-to-reviewed-PR workflow. It is an example of a bounded workflow pattern, not independent evidence that a software factory improves delivery outcomes.

## Further reading

- [DORA research](https://dora.dev/research/) — software delivery and organizational performance.
- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents) — agent workflow design.
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — risk management context.
