# News collection automation

The repository includes a GitHub Actions workflow that runs once a day, reads RSS/Atom feeds in `config/feeds.json` (including selected coding-agent release feeds), and commits a dated Markdown **draft** to `main`. The raw collection is published automatically, clearly marked as unverified, and contains titles, excerpts, source links, and dates. It deliberately does not ask an LLM to invent a finished news summary.

A second workflow opens a weekly editorial issue on Monday at 09:00 UTC. It collects links to the previous week's daily files and provides a human curation checklist; it never auto-publishes a roundup. See [`EDITORIAL_PROCESS.md`](EDITORIAL_PROCESS.md).

## Enable it

1. Push this repository to GitHub.
2. Ensure the default `GITHUB_TOKEN` has **Read and write permissions** under **Settings → Actions → General → Workflow permissions**.
3. The workflow runs at 08:17 and 12:17 UTC; the second run is a fallback if GitHub delays or misses the first. It can also be started from **Actions → Collect AI development news → Run workflow**.
4. The daily collection is committed directly to `main`. Verify primary sources before treating any item as a confirmed editorial brief.

GitHub scheduled jobs can still be delayed or missed, and schedules run from the default branch. Two staggered runs improve the chance that one executes; the workflow creates at most one dated draft per day and skips an existing file. Runs are serialized to prevent scheduled and manual runs from racing.
Each run also removes generated `daily/drafts/YYYY-MM-DD.md` files outside the most recent 15 calendar days (including today); those deletions are committed automatically. Editorial daily notes (`daily/YYYY-MM-DD.md`) are never pruned.

## Optional external trigger for reliability

GitHub's built-in scheduler is best-effort. For an independent daily trigger, configure a cron-job.org HTTP job at `0 13 * * *` in UTC. It can dispatch the same workflow; if the daily file already exists, the workflow safely exits without publishing a duplicate.

- **Method:** `POST`
- **URL:** `https://api.github.com/repos/venturaproject/ai-software-development/actions/workflows/collect-news.yml/dispatches`
- **Headers:**
  - `Accept: application/vnd.github+json`
  - `X-GitHub-Api-Version: 2022-11-28`
  - `Content-Type: application/json`
  - `Authorization: Bearer <fine-grained-token>`
- **Body:** `{"ref":"main"}`
- Create a fine-grained GitHub token restricted to this repository with **Actions: read and write** permission. Store it only in cron-job.org's protected request-header configuration, never in the URL or repository. A successful dispatch normally returns HTTP `204`.

## Change sources

Edit [`config/feeds.json`](config/feeds.json). Keep the list focused and prefer first-party engineering blogs and release feeds. A feed outage is reported in the Action log; it should not silently be treated as proof that no news exists.

## What is and is not automated

- **Automated:** fetch public RSS/Atom feeds, deduplicate items, publish a dated raw collection, and prune stale generated drafts.
- **Not automated:** deciding whether an announcement is important, verifying performance or availability claims, comparing products, or writing editorial conclusions.
- **Community sources:** Reddit and similar community sites are discovery leads, not validated announcements. They are listed in [`DISCOVERY.md`](DISCOVERY.md); follow claims to primary sources before using them in an editorial brief. Reddit RSS is not included in the scheduled workflow because access is not reliable in this environment.
- **Not included:** an LLM API key or paid service. If AI summaries are added later, require source-grounded citations and human review, and store API credentials as GitHub Actions secrets—not in the repository.

## Run locally

```bash
python3 scripts/collect_news.py --date 2026-12-17
```

The script uses only the Python standard library.
