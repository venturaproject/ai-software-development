# Decision guide: should this task use AI or an agent?

Start with the task and its risks, not with a product. AI is optional; a deterministic script, query, test, or human workflow may be simpler and safer.

## Quick decision path

1. **Can the task be fully specified as deterministic rules?**
   - Yes: prefer a script, API, query, or existing automation.
   - No: continue.
2. **Does it need judgment over ambiguous language, examples, or code?**
   - Yes: an AI assistant may help explain, draft, classify, or propose options.
   - No: conventional automation is likely enough.
3. **Must the system take multiple actions and inspect intermediate results?**
   - Yes: consider an agent, but constrain task scope, tools, and execution environment.
   - No: use a single model call or assistant interaction rather than an agent loop.
4. **Can success be checked independently and cheaply?**
   - No: first improve the specification, tests, or human review path.
   - Yes: continue with a bounded pilot.
5. **Could an error expose secrets, alter production, affect users, or create irreversible cost?**
   - Yes: do not delegate that action autonomously. Add isolation, least privilege, explicit approval, and rollback—or keep the action human-operated.

## Match approach to task

| Task shape | Starting approach | Why |
|---|---|---|
| Formatting, renaming, mechanical migrations | Deterministic tooling, with AI help for planning exceptions | Rules are explicit; deterministic output is easier to validate. |
| Explain unfamiliar code | Read-only assistant with file references | Useful when context is broad, while a human checks the explanation. |
| Draft a small code change | Coding agent in a branch/worktree, with tests and review | Agent actions are bounded and the diff is inspectable. |
| Generate tests for known behavior | Assistant or coding agent; human validates assertions | The behavior can be specified, but generated tests can encode wrong assumptions. |
| Categorize noisy unstructured input | Model-assisted classification with confidence thresholds and fallback | A model can handle ambiguity; uncertain cases need another path. |
| Operate production, alter data, manage credentials | Human-owned procedure; AI may explain or prepare a proposal | High impact and difficult rollback make autonomous action inappropriate by default. |
| Repeated multi-step workflow with stable checks | Orchestrated agent workflow only after a simpler pilot | Orchestration adds failure modes and should earn its complexity. |

## Risk tiers

- **Low:** read-only explanation, draft text, local reversible change.
- **Moderate:** source edits or tool calls in a sandbox/branch; tests and review required.
- **High:** external side effects, customer data, credentials, production systems, money, security controls, or irreversible actions.

Risk is contextual. A “read” action can still expose confidential information; a test command can execute untrusted code.

## Before trying an agent

- Write acceptance criteria and define a stop condition.
- Provide only the context it needs; mark untrusted content as data.
- Restrict filesystem, shell, network, and credentials.
- Use a disposable environment for untrusted code or tools.
- Decide which actions require human confirmation.
- Define verification independent of the agent's own claims.
- Track total cost, including failures, retries, review, and rework.

## When to stop or fall back

Stop when scope expands unexpectedly, the system asks for out-of-scope access, evidence is contradictory, checks cannot run, or the agent repeats a failed strategy. Fall back to a human or deterministic process; do not broaden permissions just to force completion.

Related: [Agent security](concepts/agent-security.md) · [Human-in-the-loop](concepts/human-in-the-loop.md) · [Failure modes](FAILURE_MODES.md)
