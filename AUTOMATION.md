# News collection automation

The repository includes an optional GitHub Actions workflow that runs once a day, reads RSS/Atom feeds in `config/feeds.json` (including selected coding-agent release feeds), and opens a dated Markdown **draft** containing titles, excerpts, source links, and dates. It deliberately does not ask an LLM to invent a finished news summary.

A second workflow opens a weekly editorial issue on Monday at 09:00 UTC. It collects links to the previous week's daily files and provides a human curation checklist; it never auto-publishes a roundup. See [`EDITORIAL_PROCESS.md`](EDITORIAL_PROCESS.md).

## Enable it

1. Push this repository to GitHub.
2. In the repository, open **Settings → Actions → General** and allow workflows to create pull requests.
3. Ensure the default `GITHUB_TOKEN` has **Read and write permissions** under **Settings → Actions → General → Workflow permissions**.
4. The workflow runs daily at 08:00 UTC and can also be started from **Actions → Collect AI development news → Run workflow**.
5. Review the generated pull request, verify claims against the linked primary sources, then edit and merge.

GitHub scheduled jobs can be delayed, and schedules run from the default branch. The workflow creates at most one dated draft per day and skips an existing file.
Each run also removes generated `daily/drafts/YYYY-MM-DD.md` files outside the most recent 15 calendar days (including today). Those deletions are included in the review pull request and take effect when it is merged. Editorial daily notes (`daily/YYYY-MM-DD.md`) are never pruned.

## Change sources

Edit [`config/feeds.json`](config/feeds.json). Keep the list focused and prefer first-party engineering blogs and release feeds. A feed outage is reported in the Action log; it should not silently be treated as proof that no news exists.

## What is and is not automated

- **Automated:** fetch public RSS/Atom feeds, deduplicate items, create a dated draft, prune stale generated drafts, and open a pull request.
- **Not automated:** deciding whether an announcement is important, verifying performance or availability claims, comparing products, or writing editorial conclusions.
- **Community sources:** Reddit and similar community sites are discovery leads, not validated announcements. They are listed in [`DISCOVERY.md`](DISCOVERY.md); follow claims to primary sources before using them in an editorial brief. Reddit RSS is not included in the scheduled workflow because access is not reliable in this environment.
- **Not included:** an LLM API key or paid service. If AI summaries are added later, require source-grounded citations and human review, and store API credentials as GitHub Actions secrets—not in the repository.

## Run locally

```bash
python3 scripts/collect_news.py --date 2026-12-17
```

The script uses only the Python standard library.
