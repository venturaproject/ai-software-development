# AI software development radar

A map of areas to watch, the questions worth asking, and the kinds of evidence that matter. This is a living framework, not a ranking of vendors.

## Radar dimensions

| Area | Signals to track | Questions |
|---|---|---|
| Models and inference | coding ability, long-context behavior, latency, cost, local inference | Is the result reproducible on representative engineering tasks? |
| Coding environments | IDE, terminal, browser, desktop, repository agents | What can the agent inspect and change? Can work be resumed and audited? |
| Harnesses and protocols | tools, MCP, skills, hooks, permissions, packages | Are configuration and tool behavior portable, pinned, and reviewable? |
| Context and knowledge | indexing, retrieval, code maps, memory | Is context relevant, fresh, permission-aware, and traceable? |
| Planning and autonomy | task decomposition, delegation, multi-agent workflows | Does added autonomy outperform a simpler workflow on real tasks? |
| Verification | tests, evals, review, static analysis, security | What catches plausible but incorrect changes? |
| Delivery lifecycle | issue-to-PR, CI, deployment, incident response | Which stages are improved, and what remains human-owned? |
| Security and governance | prompt injection, supply chain, privacy, audit | What is the blast radius if the agent or a dependency is compromised? |
| Organization and economics | adoption, skills, cost, throughput, quality | Are outcomes improving after review and rework are counted? |

## Signal maturity

Label a development using evidence, not excitement:

- **Research:** paper, prototype, or benchmark; operational use may be limited.
- **Preview:** early access or limited availability; expect change and gaps.
- **Available:** documented and usable, but suitability still depends on the use case.
- **Validated in practice:** independently evaluated in a representative workflow.
- **Established practice:** repeated evidence, understood failure modes, and mature operational controls.

These are descriptive labels, not endorsements. A product can be available while its claimed benefits remain unvalidated.

## Monthly review questions

1. What capability became possible or materially easier?
2. What got cheaper, faster, safer, or more reliable—and what evidence supports that?
3. Which task classes still fail, and how are failures detected?
4. Did the development shift work to review, testing, or operations rather than remove it?
5. What new permissions, data exposure, or supply-chain risks appeared?
6. Which claims are marketing, benchmark results, independent evaluations, or production evidence?

## Backlog

Use issues or pull requests to suggest radar changes. Add a dated evidence link; do not rank a vendor without a clear, repeatable comparison method.
