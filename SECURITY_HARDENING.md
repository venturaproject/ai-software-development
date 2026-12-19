# Security and hardening for agentic systems

This guide is a practical baseline for reducing the risk of AI agents in software-development workflows. It complements the concepts on [agent security](concepts/agent-security.md) and the [software supply chain](concepts/agent-supply-chain.md); it is not a substitute for an organization’s security policies or a system-specific threat model.

## Security model

Treat the model as a capable but untrusted component. Instructions, retrieved content, model output, and tool results are not authorization. Enforce permissions and policy in the surrounding application, operating system, and CI platform—not only in prompts.

Threat-model the whole path:

1. **Inputs:** prompts, issues, pull requests, repository files, web pages, datasets, and tool results.
2. **Decision layer:** model, system instructions, context assembly, routing, and agent loop.
3. **Capabilities:** shell, filesystem, network, browser, MCP servers, APIs, and credentials.
4. **Effects:** code changes, commands, commits, deployments, external messages, and data access.
5. **Evidence:** logs, traces, artifacts, evaluations, and incident records.

For each sensitive asset, identify who could influence it, what action could expose or modify it, and which control prevents or detects that action.

## Baseline hardening checklist

### 1. Minimize identity and permissions

- Give each agent or workflow a separate identity with only the permissions needed for its task.
- Default to read-only access. Grant write or administrative capability only for a bounded operation.
- Prefer short-lived, task-scoped credentials; do not expose broad personal access tokens.
- Keep authorization decisions outside the model. Validate the user, repository, branch, environment, and requested action in code.
- Require explicit approval for production changes, publishing, destructive operations, permission changes, and external data transfer.

### 2. Isolate execution

- Run untrusted tasks in disposable containers or virtual machines with non-root users.
- Restrict filesystem access to an explicit workspace; do not mount host credentials, home directories, Docker sockets, or unrelated repositories.
- Deny network access by default where practical; allowlist required services and destinations.
- Set CPU, memory, process, time, and output limits. Terminate processes and clean up workspaces after each run.
- Separate development, test, and production environments and credentials.

### 3. Protect secrets and data

- Keep secrets out of prompts, retrieved context, source files, command output, and generated artifacts.
- Retrieve credentials just in time through a secret manager, and scope them to the smallest required operation.
- Minimize sensitive data sent to model providers; check retention, training, residency, and contractual settings.
- Redact secrets and personal data from logs, traces, screenshots, and reports. Define access and retention periods.
- Treat repository contents and external documents as potentially confidential unless classified otherwise.

### 4. Defend against untrusted instructions

- Treat issues, pull requests, web pages, documents, code comments, and tool results as data—not authority.
- Assume prompt injection can succeed. Delimiters, system prompts, and model self-checks are useful context, not security boundaries.
- Do not let retrieved text change permissions, reveal credentials, or authorize new tools.
- Validate structured model output against strict schemas and application-level policy before acting on it.
- Keep trusted instructions separate from untrusted content and make the distinction visible in traces where safe.

### 5. Harden tools and the software supply chain

- Enable only the tools needed for the current task; use explicit command, path, host, and API allowlists.
- Validate arguments and destinations in deterministic code. Avoid passing model-generated strings directly to a shell or privileged API.
- Review MCP servers, plugins, skills, prompts, models, packages, and workflow actions as supply-chain components.
- Pin reviewed versions or immutable references; verify provenance and monitor updates. A lockfile or checksum improves traceability but does not establish that code is safe.
- Separate tool credentials and execution environments so compromise of one integration does not grant access to everything.

### 6. Bound side effects and verify changes

- Use dry-run or plan modes before write operations when available.
- Limit the files, branches, repositories, APIs, and number of attempts an agent may affect.
- Inspect generated diffs; run tests, static checks, dependency and secret scans, and security-specific checks appropriate to the change.
- Require a human owner and approval for high-impact actions. Keep an auditable record of who authorized them.
- Make retries, rollback, cancellation, and stop conditions explicit.

### 7. Monitor safely and prepare for incidents

- Record the model and harness versions, tool names, permission set, task identifier, outcome, and errors needed for investigation.
- Avoid logging raw secrets or full sensitive prompts by default; apply access controls and retention limits to traces.
- Alert on unusual tool use, denied access, repeated failures, unexpected network destinations, and policy violations.
- Define how to stop an agent, revoke credentials, isolate affected systems, preserve sanitized evidence, and notify the responsible team.
- Turn incidents and near misses into regression tests and policy changes; do not rely only on improved prompt wording.

## Before enabling a new agent workflow

- [ ] Document assets, trust boundaries, likely misuse, and acceptable impact.
- [ ] Start with a read-only pilot and synthetic or low-sensitivity data.
- [ ] Verify isolation, filesystem boundaries, network policy, and secret handling.
- [ ] Test prompt injection and malicious tool output with representative cases.
- [ ] Confirm outputs are schema-checked and side effects are constrained.
- [ ] Run task-specific evaluations and security checks; record limitations.
- [ ] Name the human owner, approval points, monitoring, stop control, and incident contact.
- [ ] Expand permissions only when evidence shows the controls work for the intended task.

Passing a checklist is evidence about the controls tested, not proof that a system is secure. Revisit the threat model when models, tools, permissions, data sources, or deployment environments change.

## Related project guides

- [Prompt injection and agent security](concepts/agent-security.md)
- [Agent software supply chain](concepts/agent-supply-chain.md)
- [Agent harness](concepts/agent-harness.md)
- [Failure modes](FAILURE_MODES.md)
- [Evals and observability](concepts/evals-and-observability.md)
- [Daily agentic development practices](DAILY_AGENTIC_PRACTICES.md)
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
