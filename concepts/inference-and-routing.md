# Inference and model routing

**Inference** is the process of running a model to produce outputs. **Model routing** selects among models or services based on factors such as task type, latency, cost, privacy, or capability.

## Example

A local model can handle repository classification; a stronger hosted model is used only for tasks requiring complex reasoning, if policy permits. The routing decision is logged and tested against a fixed task set.

Routing adds complexity: model behavior differs, fallbacks can fail, and data may cross trust boundaries. Compare quality and total cost under realistic workloads, and disclose when data leaves a local environment.
