#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Collect RSS/Atom entries into a reviewable daily Markdown draft."""

import argparse
import html
import json
import email.utils
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FEEDS_PATH = ROOT / "config" / "feeds.json"
DAILY_DIR = ROOT / "daily"
DAILY_DRAFT_DIR = DAILY_DIR / "drafts"
DRAFT_RETENTION_DAYS = 15
DAILY_DRAFT = re.compile(r"(\d{4}-\d{2}-\d{2})\.md\Z")
KEYWORDS = re.compile(
    r"\b(ai|agent|artificial intelligence|copilot|llm|model|"
    r"software|developer|coding| MCP|open.?source|engineering)\b",
    re.IGNORECASE,
)
ATOM = "{http://www.w3.org/2005/Atom}"
CONTENT = "{http://purl.org/rss/1.0/modules/content/}"


def clean(value: str) -> str:
    value = re.sub(r"<[^>]+>", " ", value or "")
    return re.sub(r"\s+", " ", html.unescape(value)).strip()


def text(node: ET.Element, *paths: str) -> str:
    for path in paths:
        found = node.find(path)
        if found is not None and found.text:
            return found.text.strip()
    return ""


def parse_items(xml_data: bytes, source: str, match_all: bool = False) -> list[dict[str, str]]:
    root = ET.fromstring(xml_data)
    entries = root.findall(".//item") or root.findall(f".//{ATOM}entry")
    items = []
    for entry in entries:
        title = clean(text(entry, "title", f"{ATOM}title"))
        link = text(entry, "link")
        if not link:
            atom_link = entry.find(f"{ATOM}link")
            link = atom_link.get("href", "") if atom_link is not None else ""
        summary = clean(text(entry, "description", "summary", f"{ATOM}summary",
                             f"{CONTENT}encoded"))
        published = text(entry, "pubDate", "published", "updated",
                         f"{ATOM}published", f"{ATOM}updated")
        if title and link and (match_all or KEYWORDS.search(f"{title} {summary}")):
            items.append({
                "title": title, "link": link, "summary": summary[:400],
                "published": published, "source": source,
            })
    return items


def published_at(value: str) -> datetime | None:
    if not value:
        return None
    try:
        parsed = email.utils.parsedate_to_datetime(value)
    except (TypeError, ValueError):
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def prune_old_drafts(reference_date: date) -> list[Path]:
    """Delete only generated daily drafts outside the retention window."""
    cutoff = reference_date - timedelta(days=DRAFT_RETENTION_DAYS - 1)
    removed = []
    for path in DAILY_DRAFT_DIR.glob("*.md"):
        match = DAILY_DRAFT.fullmatch(path.name)
        if not match:
            continue
        try:
            draft_date = date.fromisoformat(match.group(1))
        except ValueError:
            continue
        if draft_date < cutoff:
            path.unlink()
            removed.append(path)
    return removed


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", type=date.fromisoformat, default=date.today())
    args = parser.parse_args()
    removed = prune_old_drafts(args.date)
    if removed:
        print(f"Removed {len(removed)} draft(s) outside the {DRAFT_RETENTION_DAYS}-day window.")
    target = DAILY_DRAFT_DIR / f"{args.date.isoformat()}.md"
    if target.exists():
        print(f"Draft already exists: {target.relative_to(ROOT)}")
        return 0

    feeds = json.loads(FEEDS_PATH.read_text(encoding="utf-8"))
    all_items: list[dict[str, str]] = []
    errors = []
    feed_limits: dict[str, int] = {}
    for feed in feeds:
        feed_limits[feed["name"]] = feed.get("max_items", 8)
        request = urllib.request.Request(
            feed["url"], headers={"User-Agent": "AI-Software-Development-Digest/1.0"}
        )
        try:
            with urllib.request.urlopen(request, timeout=25) as response:
                all_items.extend(parse_items(
                    response.read(), feed["name"], feed.get("match_all", False)
                ))
        except (urllib.error.URLError, TimeoutError, ET.ParseError, OSError) as exc:
            errors.append(f"- {feed['name']}: `{type(exc).__name__}`")

    deduped = {}
    for item in all_items:
        deduped[item["link"]] = item
    cutoff = datetime.now(timezone.utc) - timedelta(days=7)
    recent = [
        item for item in deduped.values()
        if (published_at(item["published"]) is None
            or published_at(item["published"]) >= cutoff)
    ]
    recent = sorted(
        recent,
        key=lambda item: published_at(item["published"]) or datetime.min.replace(tzinfo=timezone.utc),
        reverse=True,
    )
    source_counts: dict[str, int] = {}
    items = []
    for item in recent:
        source = item["source"]
        if source_counts.get(source, 0) >= feed_limits.get(source, 8):
            continue
        items.append(item)
        source_counts[source] = source_counts.get(source, 0) + 1
        if len(items) == 30:
            break

    lines = [
        f"# Daily brief — {args.date.isoformat()}", "",
        "> **Status:** Automatically collected draft; editorial review required.",
        "> Automatically collected from configured feeds. This is not an editorial brief.",
        "> Verify publication dates, claims, relevance, and source links before editing/merging.", "",
        f"**Collected:** {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}  ",
        f"**Matching items:** {len(items)}", "",
        "## Items to review", "",
    ]
    if items:
        for item in items:
            lines.extend([
                f"### [{item['title']}]({item['link']})", "",
                f"- **Source:** {item['source']}",
                f"- **Published:** {item['published'] or 'Not provided by feed'}",
                f"- **Feed excerpt:** {item['summary'] or 'No excerpt provided'}",
                "- **Why it matters / verification:** _Add after reviewing the source._", "",
            ])
    else:
        lines.extend(["No matching items were collected. Check feed availability and keywords.", ""])
    lines.extend(["## Feed errors", ""] if errors else [])
    lines.extend(errors)
    lines.extend(["", "## Editorial summary", "", "_Complete after reviewing the primary sources._", ""])
    DAILY_DRAFT_DIR.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(lines), encoding="utf-8")
    print(f"Created {target.relative_to(ROOT)}")
    if errors:
        print("Feed errors:\n" + "\n".join(errors), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
