# News-to-knowledge editorial process

The daily collector automatically publishes a raw, clearly labeled **inbox** of feed items. It is not a verified editorial brief. The weekly review turns a manageable number of signals into accurate, useful, durable material.

## Weekly cadence

GitHub Actions opens a weekly editorial issue on Monday (or on manual dispatch). Close it only after the review is complete or explicitly deferred.

1. **Scan** the linked daily collection drafts from the previous Monday–Sunday. Check feed errors and include relevant community leads from [Discovery sources](DISCOVERY.md).
2. **Verify** candidate claims in their primary release, paper, documentation, issue, or repository. Record the publication date and checked date.
3. **Score** candidate items using the rubric below. Prefer a few high-signal items over a full recap.
4. **Select** up to three items for the weekly brief. If nothing clears the bar, publish no roundup and note why.
5. **Promote** durable ideas to a concept page, new capabilities to the watchlist, and repeatable lessons to a case study or experiment.
6. **Close the loop:** correct outdated pages, update source subscriptions if worthwhile, and open a follow-up issue for unanswered questions.

## Signal rubric

Score each from **0 (low/unknown)** to **2 (strong, supported)**:

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| Developer relevance | No clear software-development impact | Niche or indirect impact | Concrete workflow/capability change |
| Evidence quality | Unverified or promotional only | Primary source, limited validation | Reproducible or independently corroborated |
| Novelty | Repackaged/old signal | Incremental change | Material new capability, result, or risk |
| Transferability | Demo-specific | Useful in a narrow setup | General lesson or clearly documented scope |

Use the score to structure judgment, not as an automatic ranking. Usually select items scoring **5+ out of 8**, with evidence quality at least 1. A security incident or important deprecation may merit coverage even if the total is low; explain the exception.

## Evidence and risk checks

- Separate **what the source says**, **what we observed**, and **our interpretation**.
- Label research, preview, general availability, and independently validated practice accurately.
- For benchmark claims, record task set/version, model, harness, tools, budget, date, and scoring. See [BENCHMARKS.md](BENCHMARKS.md).
- For community posts, use them as leads; verify important claims at the primary source.
- For first-party projects such as Tooler, disclose ownership and do not present project documentation as independent validation.
- Do not repeat unsupported productivity multipliers or compare scores from different benchmark setups as if they were equivalent.

## Where knowledge belongs

- **Dated event or release:** `daily/YYYY-MM-DD.md`
- **Recurring durable concept:** `concepts/`
- **Tool or model to monitor:** `WATCHLIST.md`
- **Reproducible workflow:** `case-studies/`
- **Measured comparison:** `experiments/`
- **Source directory or community lead:** `DISCOVERY.md` or `SOURCES.md`

Keep dates on fast-moving facts. When something changes, update the durable page and preserve important historical context rather than silently making an old claim look current.

## Community loop

Use [GitHub Discussions](https://github.com/venturaproject/ai-software-development/discussions) for questions, proposed topics, and experience reports. Use the issue forms for source suggestions, concept requests, or experiment proposals. Move durable, verified answers into the repository so the result remains discoverable.
