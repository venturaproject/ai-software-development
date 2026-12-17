# Coding agents

A **coding agent** is an AI-enabled system that can work through software tasks using a combination of repository context, a model, and tools such as file editing, search, shell commands, and tests. The term covers a wide range of autonomy; it does not imply the system can safely complete a task without supervision.

## Example

Given a small bug report, an agent can inspect the code, identify a candidate change, edit files, run targeted tests, and report a diff. The engineer still checks whether the fix matches the intended behavior, whether tests are meaningful, and whether the change is safe to merge.

## Good first tasks

- Explain unfamiliar code with file references.
- Draft tests for a known behavior.
- Make a small, reversible change with clear acceptance criteria.
- Summarize CI failures or propose documentation updates.

Avoid starting with broad migrations, unclear requirements, production access, or changes that cannot be tested and reviewed.

Related: [Agent harness](agent-harness.md), [Human-in-the-loop](human-in-the-loop.md).
