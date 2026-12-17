#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Open one weekly editorial issue from the previous week's collected briefs."""

import argparse
import os
import subprocess
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNER = "venturaproject"
REPO = "ai-software-development"


def render_body(start: date, end: date, candidates: str,
                iso_year: int, iso_week: int) -> str:
    return f"""## Review window

**{start.isoformat()} through {end.isoformat()} (UTC; previous completed Monday–Sunday)**

## Collected briefs and leads

{candidates}

## Editorial checklist

- [ ] Check feed errors and any important community leads.
- [ ] Verify candidate claims against primary sources and record dates.
- [ ] Score items with the [signal rubric](https://github.com/{OWNER}/{REPO}/blob/main/EDITORIAL_PROCESS.md).
- [ ] Select up to three items for the weekly roundup, or record why none qualify.
- [ ] Promote durable learning to concepts, watchlist, case studies, or experiments.
- [ ] Review first-party claims and disclose conflicts of interest.
- [ ] Correct stale information and open follow-up issues where useful.
- [ ] Publish the roundup as `weekly/{iso_year}-W{iso_week:02d}.md` if there is enough signal.

**Editorial guide:** [News-to-knowledge process](https://github.com/{OWNER}/{REPO}/blob/main/EDITORIAL_PROCESS.md)

_This issue is a human review prompt. It does not automatically summarize or endorse collected claims._
"""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", type=date.fromisoformat, default=date.today(),
                        help="Reference date (defaults to today; useful for testing)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print the proposed issue without creating it")
    args = parser.parse_args()

    # Find the most recently completed Sunday, even for a manual run mid-week.
    end = args.date - timedelta(days=args.date.weekday() + 1)
    start = end - timedelta(days=6)
    iso_year, iso_week, _ = end.isocalendar()
    title = f"Weekly editorial review — {iso_year}-W{iso_week:02d}"

    candidate_files = []
    current = start
    while current <= end:
        candidate_files.extend(sorted((ROOT / "daily").glob(f"{current.isoformat()}*.md")))
        current += timedelta(days=1)

    if candidate_files:
        candidates = "\n".join(
            f"- [{path.relative_to(ROOT)}]"
            f"(https://github.com/{OWNER}/{REPO}/blob/main/{path.relative_to(ROOT).as_posix()})"
            for path in candidate_files
        )
    else:
        candidates = "_No daily collection files found on the default branch for this period._"

    if args.dry_run:
        print(f"Title: {title}\n\n{render_body(start, end, candidates, iso_year, iso_week)}")
        return 0

    repository = os.environ.get("GITHUB_REPOSITORY", f"{OWNER}/{REPO}")
    pull_request_query = [
        "gh", "pr", "list", "--repo", repository, "--state", "open",
        "--search", "News collection draft in:title", "--limit", "100",
        "--json", "title,url",
    ]
    pull_request_result = subprocess.run(
        pull_request_query, check=True, capture_output=True, text=True
    )
    import json
    open_prs = [
        pr for pr in json.loads(pull_request_result.stdout)
        if pr.get("title", "").startswith("News collection draft:")
    ]
    if open_prs:
        open_pr_links = "\n".join(
            f"- [{pr['title']}]({pr['url']})" for pr in open_prs
        )
        candidates += f"\n\n### Open daily collection pull requests\n\n{open_pr_links}"
    elif not candidate_files:
        candidates += "\n\nCheck the [Actions page](https://github.com/venturaproject/ai-software-development/actions) to confirm the collector ran."

    body = render_body(start, end, candidates, iso_year, iso_week)
    query = ["gh", "issue", "list", "--repo", repository, "--state", "all",
             "--limit", "1000", "--json", "title"]
    result = subprocess.run(query, check=True, capture_output=True, text=True)
    issues = json.loads(result.stdout)
    if any(issue.get("title") == title for issue in issues):
        print(f"Weekly review already exists: {title}")
        return 0

    created = subprocess.run(
        ["gh", "issue", "create", "--repo", repository, "--title", title, "--body", body],
        check=True, capture_output=True, text=True,
    )
    print(created.stdout.strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
