# Evals and observability

**Evaluations (evals)** are repeatable checks of AI system behavior against examples, rubrics, or task outcomes. **Observability** captures enough information about runs—inputs, tool calls, outputs, errors, and timing—to understand behavior and investigate failures, subject to privacy and retention rules.

## Example

For an agent that fixes a known class of bugs, build a set of representative issues with expected tests or outcomes. Track task success, regressions, tool failures, review changes, and cost. Add adversarial or ambiguous cases; do not score only whether the agent produced a plausible answer.

Use automated checks for repeatability and human review for qualities that are difficult to specify. Evals are evidence about tested cases, not a guarantee of correctness.

Further reading: [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents).
