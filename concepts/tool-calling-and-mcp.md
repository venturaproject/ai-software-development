# Tool calling and MCP

**Tool calling** lets a model request that an application execute a defined operation, such as searching documentation or running a test. The application—not the model—executes the tool and returns its result.

The **Model Context Protocol (MCP)** is an open protocol for connecting AI applications to external tools and context providers. It standardizes parts of that connection; it does not, by itself, make a tool trustworthy or safe.

## Engineering considerations

- Validate tool inputs and outputs, and enforce authorization in the host application.
- Give each tool only the permissions it needs.
- Treat retrieved content as untrusted input; it may contain prompt injection.
- Review server provenance, dependencies, and data handling before connecting an MCP server.

## Further reading

- [MCP documentation](https://modelcontextprotocol.io/)
- [OpenAI Agents documentation](https://platform.openai.com/docs/guides/agents)
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
