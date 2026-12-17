# Foundations of AI-assisted software development

This guide is for readers new to the area. The terminology is inconsistent across products, so treat definitions as practical working meanings rather than universal standards.

## A simple mental model

An AI-enabled development workflow has several parts:

1. **Model:** predicts or reasons over tokens from the information it receives.
2. **Context:** instructions, conversation, code, documentation, and tool results provided for the task.
3. **Harness:** the software around the model that manages context, tools, permissions, retries, and state.
4. **Tools:** operations such as reading files, editing code, running tests, or calling APIs.
5. **Environment:** the repository, shell, credentials, network access, and runtime in which tools act.
6. **Verification:** tests, review, policy checks, and monitoring used to detect incorrect or unsafe outcomes.
7. **Human decisions:** goals, risk acceptance, approval, and ownership remain with people.

A more capable model cannot compensate for missing requirements, unsafe permissions, poor tests, or an untrusted environment.

## From assistant to agent

- **Autocomplete:** suggests a continuation; a person chooses whether to accept it.
- **Assistant/chat:** responds to a request, often with limited ability to change external state.
- **Tool-using model:** can request operations that the host application executes.
- **Agent:** repeatedly observes results, chooses actions, and works toward a goal using tools.
- **Agentic workflow:** a bounded process in which one or more agents participate alongside deterministic software and human gates.

These are a spectrum, not strict product categories. Check what actions the particular system can actually perform.

## Glossary

| Term | Plain-language meaning |
|---|---|
| **Token** | A unit of text or other data processed by a model. Tokens are not exactly words; token limits and pricing are usually expressed in tokens. |
| **Context window** | The amount of input and generated content a model can consider in one interaction. A larger window does not guarantee useful attention to every detail. |
| **Inference** | Running a trained model to produce an output. |
| **Prompt** | Instructions and input supplied to a model for a particular interaction. |
| **Tool calling** | A model requests a named operation; the surrounding application validates and executes it. |
| **Harness** | The runtime and supporting configuration that gives a model context, tools, control flow, and safeguards. |
| **Coding agent** | An AI system with software-development context and tools that may inspect or modify a codebase and run checks. |
| **MCP** | Model Context Protocol, a protocol for connecting AI applications with external context and tools. |
| **RAG** | Retrieval-augmented generation: retrieve relevant material from a corpus and provide it to a model. |
| **Embedding** | A numeric representation used to compare semantic similarity or retrieve related items. |
| **Hallucination** | A plausible-sounding output that is unsupported or incorrect. Treat this as a system failure to detect, not just a user mistake. |
| **Eval** | A repeatable evaluation of a model or workflow against tasks, examples, or criteria. |
| **Grounding** | Connecting an output to verifiable sources or tool results. Grounding reduces some errors; it does not guarantee correctness. |
| **Human-in-the-loop** | A person meaningfully reviews, approves, directs, or handles exceptions in a workflow. |
| **Prompt injection** | Untrusted content tries to change an AI system's instructions or actions. |
| **Fine-tuning** | Additional model training on selected examples; distinct from supplying context at inference time. |
| **Agent memory** | Information retained or retrieved across interactions. It can become stale, leak private data, or lose provenance. |
| **Pass@k** | A metric asking whether at least one of *k* generated attempts passes a specified evaluation. It is not equivalent to one-shot success. |

## Three rules of thumb

1. A fluent response is not evidence that the code is correct.
2. Tool permissions and execution environment determine the practical blast radius.
3. Test the complete workflow—model, harness, tools, and human review—not just the model name.

## Continue learning

- [Concept index](concepts/README.md)
- [Choose an approach](DECISION_GUIDE.md)
- [Coding-agent benchmarks](BENCHMARKS.md)
- [AI software factory](concepts/ai-software-factory.md)
