# Skills and agent instructions

**Agent instructions** describe repository- or task-specific expectations, such as how to run tests or follow an architecture convention. **Skills** are reusable, usually more structured instructions for a particular type of task. Formats and support vary among agent products.

## Example

A repository instruction might say: “Run the focused test suite before the full suite; do not edit generated files.” A test-writing skill could provide a repeatable checklist for locating existing test patterns, adding a regression case, and reporting commands run.

Treat instructions as executable influence over an agent, not harmless prose. Review changes, pin external dependencies when possible, and avoid giving instructions or skills unnecessary access to secrets.

Related: [Agent harness](agent-harness.md) · [Microsoft APM](https://github.com/microsoft/apm).
