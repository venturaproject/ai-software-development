# Computer use

**Computer use** describes an AI system interacting with a graphical interface—typically by observing a screen and issuing actions such as clicks, keystrokes, or scrolling. Implementations vary: some use screenshots in an observe/act loop; others may use different visual or streaming inputs.

## Why developers should care

Computer use can operate applications that lack APIs, but it is often less deterministic than direct APIs or command-line tools. Interfaces change, actions can have side effects, and visual observations can be incomplete.

## Practical safeguards

- Prefer APIs and structured tools when they are available and appropriate.
- Use a sandbox or low-privilege account for experiments.
- Require confirmation before destructive, financial, or externally visible actions.
- Record actions and verify the resulting state rather than assuming success.

## Further reading

- [OpenAI platform documentation](https://platform.openai.com/docs/) — check current product documentation for supported computer-use capabilities.
- [Anthropic documentation](https://docs.anthropic.com/) — check current tool-use documentation and availability.

Product names, capabilities, and regional availability change quickly. Verify claims against current first-party documentation before publishing.
