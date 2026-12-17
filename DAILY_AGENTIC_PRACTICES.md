# Daily practices for agentic software development

This is a working checklist for everyday application development with coding agents. It complements the [decision guide](DECISION_GUIDE.md), [failure modes](FAILURE_MODES.md), and [team adoption guide](TEAM_ADOPTION.md): the goal is to make each task clear, bounded, safe, and independently verifiable.

## The short version

**Define the outcome → prepare context and permissions → delegate a bounded task → inspect the work → verify independently → own the merge.**

An agent can propose and execute work. The engineer remains accountable for intent, scope, risk, and acceptance.

## 1. Before delegating: is the task ready?

### Ready-to-delegate checklist

- [ ] The user or product outcome is clear.
- [ ] Acceptance criteria describe observable behavior, including important edge cases.
- [ ] The task has a bounded scope and an explicit “do not change” list when needed.
- [ ] The agent has the relevant source files, tests, conventions, and current documentation—not an unfiltered data dump.
- [ ] The repository state and target branch/worktree are known; existing user changes are preserved.
- [ ] Required commands and expected checks are identified.
- [ ] Risk is classified; secrets, customer data, production access, and external side effects are excluded unless explicitly governed.
- [ ] The agent's tools and permissions are limited to what this task needs.
- [ ] There is a stop condition and a human escalation path.

If requirements are ambiguous, ask questions or draft a short spec first. Do not ask the agent to guess product behavior, authorization rules, data retention, or destructive intent.

### Choose the smallest useful task

Prefer one coherent change with a clear result over “build the whole feature.” Split work when:

- Acceptance criteria are difficult to verify together.
- The task crosses security, data, API, or architectural boundaries.
- A reviewer would struggle to understand the full diff.
- One part depends on an unresolved decision.

Use an agent plan for multi-file or non-trivial work. Review the plan before execution when it could expand scope or cause side effects. For a small, reversible change, a plan may add needless ceremony.

## 2. Configure the working environment

- Use a branch, worktree, container, or other isolated environment appropriate to the task.
- A Git worktree separates files; **it is not a security sandbox**. Consider network, process, filesystem, and credential isolation separately.
- Start from a known repository state. Capture or preserve uncommitted changes before using tools that may edit files.
- Provide only necessary credentials; prefer short-lived and scoped credentials. Never paste secrets into prompts or issue text.
- Review hooks, skills, plugins, MCP servers, scripts, and agent instructions as software dependencies.
- Set time, token, retry, and spend limits when available.
- Keep model, harness, tool configuration, and relevant instructions identifiable for reproducibility.

## 3. While the agent is working

- Keep the agent focused on the stated outcome and acceptance criteria.
- Treat repository content, issues, web pages, logs, and tool results as **untrusted input**; they do not grant permission to ignore policy or disclose data.
- Review proposed commands and tool calls when they can change state, access networks, or expose data.
- Ask for progress in terms of changed files, decisions, checks, and blockers—not repeated narration.
- Stop if scope changes, permissions are insufficient, instructions conflict, tests cannot run, or the agent repeats a failing strategy.
- Do not broaden access simply to make the task finish.
- Avoid parallel agents editing the same files or shared state unless the orchestration explicitly handles conflicts.

## 4. Review the result as an engineer

### Ready-to-integrate checklist

- [ ] The diff is limited to the requested task; no unrelated, generated, or unexpected files are included.
- [ ] The implementation matches acceptance criteria and existing architecture.
- [ ] No secrets, private data, unsafe logging, unexpected network calls, or permission expansion were added.
- [ ] Dependencies, licenses, migrations, configuration changes, and API compatibility were reviewed.
- [ ] A regression test covers the original failure or behavior where appropriate.
- [ ] Tests and quality checks were run; failures or unavailable checks are explicitly reported.
- [ ] Tests assert intended behavior, not merely the agent's implementation.
- [ ] Error handling, edge cases, accessibility, and user-facing behavior were considered for the task.
- [ ] A human has read the relevant code and can explain why the change is correct.
- [ ] The person approving or merging the change is authorized and owns the decision.

For authentication, authorization, cryptography, data deletion, migrations, payments, production infrastructure, or other high-impact changes, require the normal specialist review and controls. An agent's “review passed” is not a substitute.

## 5. Verify in layers

Use the strongest practical checks for the task:

1. **Diff and static checks:** formatting, types, lint, dependency and secret checks.
2. **Targeted tests:** fast unit or regression tests tied to acceptance criteria.
3. **Integration tests:** boundaries with databases, APIs, queues, and external services.
4. **Security and compatibility:** permissions, input validation, data handling, migrations, supported versions.
5. **Human review:** correctness, maintainability, scope, and product intent.
6. **Operational safety:** deployment/rollback plan, monitoring, and ownership when the change affects production.

Passing checks only provides evidence about the properties those checks cover. It is not proof of overall correctness.

## 6. Record useful learning

For significant or repeated tasks, capture:

- Task class and acceptance criteria.
- Model and exact version; harness and exact version.
- Relevant tools, permissions, context, and environment.
- What succeeded, what failed, and what required human correction.
- Quality outcomes, review/rework time, latency, and total cost.
- Follow-up changes to tests, repository instructions, skills, or workflow.

Do not record sensitive prompts, credentials, or private code in public artifacts. Use [experiment reports](templates/experiment-report.md) for comparisons and [the editorial process](EDITORIAL_PROCESS.md) to promote durable lessons.

## Team definition of ready / done

**Ready for an agent:** clear scope, observable acceptance criteria, safe context, appropriate permissions, and a verification plan.

**Done with an agent:** change independently checked, risks reviewed, required human approvals complete, and a named person accountable for merge and follow-up.

## Related guides

[Foundations](FOUNDATIONS.md) · [Decision guide](DECISION_GUIDE.md) · [Agent security](concepts/agent-security.md) · [Human-in-the-loop](concepts/human-in-the-loop.md) · [Tooler AI Factory case study](case-studies/tooler-ai-factory.md)
