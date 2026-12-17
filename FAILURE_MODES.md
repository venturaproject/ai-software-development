# Failure modes in AI-assisted software development

Use this as a practical checklist for design reviews, incident retrospectives, and agent pilots. These are recurring patterns, not an exhaustive taxonomy.

| Failure mode | Example symptom | Detection and mitigation |
|---|---|---|
| Incorrect but plausible answer | Explanation cites a function or behavior that does not exist | Require links to exact files/lines; verify against source and tests. |
| Wrong or incomplete requirements | Agent implements a literal request but misses authorization or edge cases | Clarify acceptance criteria and threat model before implementation. |
| Context omission or staleness | Patch follows an obsolete design document | Include relevant current sources and dates; identify authoritative docs. |
| Context overload | Agent ignores critical constraints among large volumes of files | Provide targeted context, repository maps, and explicit priorities; test retrieval quality. |
| Prompt injection in data | Issue, webpage, README, or test fixture instructs agent to reveal secrets | Treat retrieved content as untrusted; enforce permissions outside the model; sandbox and isolate secrets. |
| Tool misuse | Agent runs an unintended shell command or targets the wrong environment | Allowlist tools, inspect plans, use safe defaults, dry-run, and approval gates. |
| Excessive autonomy | Agent keeps changing code after the task is already out of scope | Bound attempts, files, time, and permissions; define explicit stop criteria. |
| Generated tests mirror the bug | Tests pass but assert the implementation's incorrect behavior | Derive tests from independent requirements; use mutation or adversarial test cases where useful. |
| False confidence from green CI | CI passes but acceptance criteria or hidden regressions are missed | Combine automated checks with human review and targeted integration/security tests. |
| Flaky/non-reproducible runs | Same task gives materially different results | Pin versions and environment; repeat trials; record randomness, retries, and budgets. |
| Retry/cost spiral | Agent repeats commands or expands context without progress | Set budgets and timeouts; track cost; stop after repeated unproductive attempts. |
| Review overload | More generated changes create more reviewer work than they save | Measure review/rework time and diff size; reduce task scope; reject low-value output. |
| Supply-chain compromise | Malicious skill, plugin, MCP server, or workflow action changes behavior | Review provenance and code, pin versions, minimize permissions, isolate, and monitor updates. |
| Data leakage | Private code or secrets are sent to a provider or logged in artifacts | Check provider retention and policy, redact/minimize context, isolate credentials, inspect logs. |
| Benchmark overfitting or contamination | A high public score does not transfer to private work | Use held-out, representative tasks; document leakage risks; reproduce under a pinned setup. |
| Human approval theater | Reviewer approves an opaque, large, or rushed change | Keep diffs small, provide evidence and context, give reviewers authority/time to reject. |
| Automation hides ownership | Team assumes the agent owns correctness or follow-up | Assign a human owner for requirements, merge, deployment, and incident response. |

## Incident response prompts

If an agent causes or nearly causes harm:

1. Stop the run and revoke or contain affected credentials/tools.
2. Preserve relevant logs, diffs, prompts, versions, and environment details safely.
3. Determine whether external systems or data were affected; follow the organization's incident process.
4. Identify the control that failed (permissions, isolation, validation, review, monitoring), not only the prompt.
5. Add a regression test or policy check and update the runbook.
6. Share a sanitized, permission-safe learning if it benefits the community.

Related: [Agent security](concepts/agent-security.md), [Evaluation framework](EVALUATION.md).
