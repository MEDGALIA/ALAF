"""Check the checklist back-link check: a mapped row must be linked from its checklist item.

Covers: a mapped row without a link is reported, the same row with a link is
not, a shortened term still finds its heading, and an unmapped item is ignored.

Usage:
    python src/tests/test_checklist_backlinks.py
"""

from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "src" / "scripts"))

from radar_sync_common import save_sheet_json  # noqa: E402
from tech_radar_analysis import find_missing_backlinks  # noqa: E402

URL = "https://example.org/guide"
CHECKLIST = """## 1. Outbound Data Controls
<!-- alaf-id: ALAF-09 -->

**VT Radar resources:** {links}

## 2. Human Approval Gate

**VT Radar resources:** none
"""


def main() -> int:
    failures = []

    def check(name: str, ok: bool) -> None:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
        if not ok:
            failures.append(name)

    tmp = Path(tempfile.mkdtemp())
    save_sheet_json(tmp / "knowledgebase.json", {"records": [
        {"resource_name": "Guide ", "url": URL, "alaf_checklist_mapping": ["Outbound Data Controls"]},
        {"resource_name": "Short", "url": "https://example.org/short", "alaf_checklist_mapping": ["Outbound Data"]},
        {"resource_name": "Unmapped", "url": "https://example.org/none", "alaf_checklist_mapping": []},
    ]})
    save_sheet_json(tmp / "dictionary.json", {"columns": []})

    missing = find_missing_backlinks(CHECKLIST.format(links="[Other](https://example.org/other)"), tmp)
    check("mapped row without a link is reported", ("Guide", "Outbound Data Controls") in missing)
    check("shortened term finds its heading", ("Short", "Outbound Data") in missing)
    check("unmapped row is ignored", all(r != "Unmapped" for r, _ in missing))

    linked = f"[Guide]({URL}), [Short](https://example.org/short)"
    check("linked rows are not reported", find_missing_backlinks(CHECKLIST.format(links=linked), tmp) == [])

    shutil.rmtree(tmp)
    print("All checks passed." if not failures else f"{len(failures)} check(s) failed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
