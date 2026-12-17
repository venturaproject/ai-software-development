# Agent memory

**Agent memory** is information retained or retrieved across interactions or tasks. It can range from a short conversation summary to a durable store of project decisions or user preferences.

## Example

An engineering assistant retrieves an approved architecture decision record when working on a service. It should include the source and date, and it should not treat an obsolete decision as current merely because it was remembered.

Memory introduces privacy, staleness, and contamination risks. Define what is stored, who can access it, how it is corrected or deleted, and how its provenance is surfaced.

Related: [Context engineering](context-engineering.md), [RAG](rag.md).
