# Software supply chain for agents

Agent instructions, skills, MCP servers, plugins, models, packages, and workflow actions are supply-chain inputs. They can change agent behavior or expand access.

## Example

Before adopting a community skill, inspect its source, pin a reviewed version, scan dependencies, test it in a sandbox, and restrict network and filesystem permissions. Update it through normal code review.

Use provenance, version pinning, least privilege, secret isolation, dependency review, and audit logs. A checksum or lockfile improves traceability; it does not prove a component is benign.

Related: [Agent security](agent-security.md), [Agent harness](agent-harness.md).
