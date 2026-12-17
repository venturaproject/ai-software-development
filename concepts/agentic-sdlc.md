# Agentic software development lifecycle

The **agentic SDLC** is a way to describe software delivery workflows where AI agents participate in one or more lifecycle activities: discovery, planning, coding, testing, review, release, or operations. It is an evolving label, not a universally agreed process standard.

## Example: bug-fix workflow

An issue is triaged by a person; an agent searches the codebase and suggests likely causes; a developer confirms the diagnosis; the agent proposes a patch and regression test in a branch; CI evaluates it; a human reviews and merges; normal release controls deploy it. Each step has an owner and a way to detect or undo mistakes.

## Design principles

- Keep tasks bounded and outcomes testable.
- Give agents scoped context and permissions.
- Use deterministic checks wherever possible.
- Preserve human accountability for requirements, review, and release decisions.
- Measure end-to-end outcomes, not agent activity.

Related: [AI software factory](ai-software-factory.md), [Agent harness](agent-harness.md).
