# Contributing

This repository aims to be a trustworthy, practical English-language guide to AI in software development.

## Licensing contributions

By submitting a contribution, you confirm that you have the right to contribute it and agree that it will be available under the applicable project license: CC BY 4.0 for documentation/artwork or MIT for software in `scripts/` and `.github/workflows/`, unless you clearly identify different terms and they are accepted before merging. Do not submit copied material without permission and attribution.

Pull requests run a local-link and feed-configuration check. The link check intentionally does not crawl external websites; external sources should be checked during editorial review because availability and anti-bot rules can produce false alarms.

## Automated collection

The scheduled GitHub Actions workflow publishes a clearly labeled, unverified RSS collection under `daily/drafts/`. See [`AUTOMATION.md`](AUTOMATION.md) for setup and limitations. It does not replace source verification or editorial review.

The weekly review workflow opens one editorial issue for the previous week's material. Follow [`EDITORIAL_PROCESS.md`](EDITORIAL_PROCESS.md) to verify, prioritize, and promote durable knowledge. GitHub Discussions is available for questions and topic proposals.

## Add a daily brief

1. Copy [`templates/daily-brief.md`](templates/daily-brief.md) to `daily/YYYY-MM-DD.md`.
2. Link the original announcement, paper, release notes, or documentation.
3. Include publication and checked dates for time-sensitive claims.
4. Separate confirmed facts from analysis, predictions, and unverified reports.
5. Explain the developer impact; avoid copying marketing language as fact.
6. Update the concept index when adding a durable concept page.
7. Apply the [evaluation framework](EVALUATION.md) before calling a development “innovative,” “production-ready,” or “transformative.”

## Quality bar

- Prefer primary sources and include enough links to verify key claims.
- Attribute benchmarks and describe their limitations where possible.
- Never include secrets, private data, or unsafe instructions.
- Correct outdated entries with a dated note or update rather than silently implying they are current.
- Keep daily notes concise; move lasting explanations into `concepts/`.

## Naming

- Daily notes: `daily/YYYY-MM-DD.md`
- Concept notes: descriptive lowercase filenames, with hyphens

## Experiments and community proposals

Use the [experiment report template](templates/experiment-report.md) for comparisons. Please propose evaluation questions via GitHub Issues before investing in a large benchmark. Source, experiment, and concept issue forms are available in the repository. Contributions should disclose affiliations or sponsorships that could affect interpretation.
