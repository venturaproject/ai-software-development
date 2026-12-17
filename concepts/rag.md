# Retrieval-augmented generation (RAG)

**RAG** retrieves relevant material from a corpus and supplies it to a model when answering or acting. In software workflows, the corpus might include source code, internal docs, tickets, or API references.

## Example

For a question about a service's retry policy, a retrieval system finds the relevant implementation and current design document, then cites both. An engineer verifies that the sources agree and are current.

RAG can improve access to knowledge; it does not guarantee relevance, correctness, or permission safety. Evaluate retrieval quality, freshness, access controls, and source citations—not only answer fluency.

Related: [Context engineering](context-engineering.md), [Agent memory](agent-memory.md).
