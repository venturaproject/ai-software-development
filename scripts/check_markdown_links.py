#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check relative Markdown and HTML links without making network requests."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HTML_LINK = re.compile(r"""(?:src|href)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)


def local_target(document: Path, raw_target: str) -> Path | None:
    target = raw_target.strip()
    if target.startswith("<") and ">" in target:
        target = target[1:target.index(">")]
    else:
        target = target.split(None, 1)[0] if target else ""
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or target.startswith("#"):
        return None
    path = unquote(parsed.path)
    if not path:
        return None
    if path.startswith("/"):
        return (ROOT / path.lstrip("/")).resolve()
    return (document.parent / path).resolve()


def main() -> int:
    failures: list[str] = []
    documents = sorted(
        path for path in ROOT.rglob("*")
        if path.is_file() and path.suffix.lower() in {".md", ".html", ".svg"}
        and ".git" not in path.relative_to(ROOT).parts
    )
    for document in documents:
        content = document.read_text(encoding="utf-8")
        targets = [match.group(1) for match in MARKDOWN_LINK.finditer(content)]
        targets += [match.group(1) for match in HTML_LINK.finditer(content)]
        for raw in targets:
            target = local_target(document, raw)
            if target is not None and not target.exists():
                failures.append(
                    f"{document.relative_to(ROOT)}: missing local target {raw!r}"
                )
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"Checked local links in {len(documents)} documentation files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
