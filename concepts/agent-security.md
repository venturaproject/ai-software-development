# Prompt injection and agent security

**Prompt injection** is an attempt to influence a model through untrusted content, such as a webpage, issue, document, or tool result. It can ask an agent to ignore instructions, disclose data, or take an unauthorized action. Defenses should not rely on the model recognizing every attack.

## Example

An agent asked to summarize an issue reads a comment that says to upload environment variables to an external URL. The comment is data, not authorization. A secure design limits filesystem and network access, keeps secrets out of agent context, validates actions in application code, and requires approval for consequential operations.

Use least privilege, sandboxing, explicit allowlists, output validation, and audit logs. Review MCP servers, skills, and dependencies as supply-chain components.

Further reading: [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) · [MITRE ATLAS](https://atlas.mitre.org/).
