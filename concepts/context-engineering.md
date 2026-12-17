# Context engineering

**Context engineering** is the practice of selecting and structuring the information available to a model for a task. It may include repository instructions, relevant files, documentation, tool results, conversation history, and retrieved knowledge.

## Example

For a change to an API endpoint, provide the endpoint code, nearby tests, API conventions, and the specific acceptance criteria. Supplying the entire repository indiscriminately can add noise; omitting the authorization rules can lead to a plausible but unsafe patch.

Keep context relevant, current, and traceable. Retrieved text and tool output are untrusted data and should not override system or security policies.

Related: [Agent harness](agent-harness.md) · [Tool calling and MCP](tool-calling-and-mcp.md).
