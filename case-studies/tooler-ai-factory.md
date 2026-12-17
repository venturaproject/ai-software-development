# Tooler: an opt-in, human-supervised AI factory pilot

> **Checked:** 2026-12-17  
> **Relationship disclosure:** Tooler is maintained by the same GitHub account that maintains this field guide. Treat this as a first-party case study, not independent validation.

[Tooler](https://github.com/venturaproject/tooler) is a modular Rust CLI for developer and operations workflows. Its documentation describes an opt-in **AI Factory pilot** that turns an eligible GitHub issue into a reviewed pull request through an explicitly gated playbook.

This is a concrete example of one bounded AI-enabled delivery workflow. Tooler as a whole is a wider developer/operations toolkit; the AI Factory pilot is one feature and should not be confused with a complete organization's software factory.

## The documented issue-to-PR flow

The [AI Factory guide](https://github.com/venturaproject/tooler/blob/main/docs/ai-factory.md) and [playbook](https://github.com/venturaproject/tooler/blob/main/playbooks/ai-factory.yml) describe these stages:

1. **Prepare:** validate issue labels, check for an existing PR, create a dedicated worktree and branch.
2. **Specify:** a read-only agent inspects the worktree and produces a specification.
3. **Approve:** a human reviews the specification and approves its exact hash.
4. **Implement:** a selected agent works in the isolated worktree.
5. **Check:** run formatting, Clippy, and Rust tests.
6. **Review:** request a separate read-only review using a different agent adapter or model.
7. **Create PR:** verify the same change snapshot passed checks and review, validate changed paths, and open a PR.

The pilot is intentionally constrained: issues need `ai-ready` and `ai-low-risk` labels; high-risk areas are excluded; it does not merge or deploy. OpenCode, Claude Code, and a custom adapter protocol are documented.

## What makes this an AI factory pattern?

- It represents a repeatable workflow rather than a free-form “ask an agent to code” prompt.
- It separates specification, implementation, and review responsibilities.
- It binds human approval to a particular spec hash.
- It records stage state and prevents later stages from silently skipping prerequisites.
- It combines model-driven work with deterministic repository checks and explicit PR boundaries.
- It keeps a human responsible for scope, approval, final review, and merge.

This is a useful architectural example of a **human-supervised agent workflow**. Whether it improves delivery outcomes is an empirical question; the documented workflow alone does not establish productivity or quality gains.

## Important limitations and threat model

The Tooler documentation itself calls out important caveats:

- A Git worktree isolates working files but is **not an OS sandbox**; agents may inherit environment variables or network access.
- GitHub issue text is untrusted input and may contain prompt injection.
- Path/secret checks reduce risk but cannot prove a diff contains no secret.
- Review by an agent is advisory and does not replace human code review.
- The workflow does not wait for GitHub Actions or prove required branch protection checks passed.
- It does not automatically clean up worktrees, artifacts, branches, or PRs.
- Its documented checks are Rust-specific; other projects need their own CI and acceptance gates.

Read the current [safety boundaries and recovery instructions](https://github.com/venturaproject/tooler/blob/main/docs/ai-factory.md#safety-boundaries-and-limitations) before using it. Never treat prompt instructions as a security boundary.

## How to evaluate it fairly

For a pilot, compare a sample of eligible low-risk issues against the team's usual workflow. Define the baseline and task criteria first. Track:

- Accepted changes that satisfy the original acceptance criteria.
- Defects, regressions, and human reviewer findings.
- Engineer time spent on specification, supervision, review, and rework.
- End-to-end lead time, including blocked/waiting time.
- Model/API and infrastructure cost.
- Safety gate behavior, denied out-of-scope tasks, and near misses.
- Completion and failure rates across multiple runs.

Pin Tooler, agent, model, and configuration versions. Report all attempts and task selection criteria. Do not infer success from one demo, one merged PR, or an agent's self-reported completion.

Use the [experiment report template](../templates/experiment-report.md) if publishing a comparison.

## Further reading

- [Tooler repository](https://github.com/venturaproject/tooler)
- [Tooler AI Factory guide](https://github.com/venturaproject/tooler/blob/main/docs/ai-factory.md)
- [Tooler AI Factory playbook](https://github.com/venturaproject/tooler/blob/main/playbooks/ai-factory.yml)
- [AI software factory concept](../concepts/ai-software-factory.md)
- [Evaluation framework](../EVALUATION.md)
