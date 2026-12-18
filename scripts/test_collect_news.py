#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Tests for daily news draft retention."""

import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

import collect_news


class PruneOldDraftsTests(unittest.TestCase):
    def test_removes_only_drafts_outside_the_15_day_window(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            daily_dir = Path(directory)
            drafts_dir = daily_dir / "drafts"
            drafts_dir.mkdir()
            old_draft = drafts_dir / "2026-12-03.md"
            oldest_kept = drafts_dir / "2026-12-04.md"
            editorial_note = daily_dir / "2026-12-01.md"
            invalid_name = drafts_dir / "not-a-date.md"
            invalid_date = drafts_dir / "2026-99-99.md"
            for path in (old_draft, oldest_kept, editorial_note, invalid_name, invalid_date):
                path.write_text("test", encoding="utf-8")

            with patch.object(collect_news, "DAILY_DRAFT_DIR", drafts_dir):
                removed = collect_news.prune_old_drafts(date(2026, 12, 18))

            self.assertEqual(removed, [old_draft])
            self.assertFalse(old_draft.exists())
            self.assertTrue(oldest_kept.exists())
            self.assertTrue(editorial_note.exists())
            self.assertTrue(invalid_name.exists())
            self.assertTrue(invalid_date.exists())


if __name__ == "__main__":
    unittest.main()
