"""Check stamp_verification row stamping: changed rows always carry the approval.

Covers: a changed row with an older stamp is restamped, an unchanged row and a
row with only an added column keep theirs, --clear blanks changed rows in
both JSON and xlsx, and a row whose summary changed counts as changed.

Usage:
    python src/tests/test_stamp_rows.py
"""

from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "src" / "scripts"))

import openpyxl  # noqa: E402

from radar_sync_common import load_sheet_json, save_sheet_json  # noqa: E402
from stamp_verification import (  # noqa: E402
    apply_json_stamps,
    apply_xlsx_stamps,
    changed_summary_row_ids,
    find_changed_row_ids,
)

JSON_DIR = REPO / "data" / "json"
XLSX = REPO / "data" / "VANTAGE-Technology-Radar.xlsx"


def main() -> int:
    failures = []

    def check(name: str, ok: bool) -> None:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
        if not ok:
            failures.append(name)

    tmp = Path(tempfile.mkdtemp())
    base, head = tmp / "base", tmp / "head"
    shutil.copytree(JSON_DIR, base)
    shutil.copytree(JSON_DIR, head)
    xlsx = tmp / "radar.xlsx"
    shutil.copy(XLSX, xlsx)

    path = head / "knowledgebase.json"
    data = load_sheet_json(path)
    edited, untouched = data["records"][0], data["records"][1]
    edited["verified_by"], edited["last_verified"] = "@old", "2020-01-01"
    edited["notes_key_takeaways"] += " Edited."
    untouched["verified_by"], untouched["last_verified"] = "@keep", "2021-01-01"
    save_sheet_json(path, data)

    # A column that exists only in head (added by the PR) is not an edit.
    base_path = base / "knowledgebase.json"
    base_data = load_sheet_json(base_path)
    added_col = base_data["records"][2]
    added_col.pop("trust_rating", None)
    save_sheet_json(base_path, base_data)

    changed = find_changed_row_ids(base, head)
    check("only the edited row counts as changed, not a row with an added column", changed == {edited["id"]})

    apply_json_stamps(head, changed, "@curator", "2026-12-22")
    rows = {r["id"]: r for r in load_sheet_json(path)["records"]}
    check("older stamp on a changed row is replaced",
          (rows[edited["id"]]["verified_by"], rows[edited["id"]]["last_verified"]) == ("@curator", "2026-12-22"))
    check("unchanged row keeps its stamp", rows[untouched["id"]]["verified_by"] == "@keep")

    cleared = apply_json_stamps(head, changed, "", "")
    apply_xlsx_stamps(xlsx, cleared, "", "")
    rows = {r["id"]: r for r in load_sheet_json(path)["records"]}
    check("clear blanks the changed row in JSON",
          (rows[edited["id"]]["verified_by"], rows[edited["id"]]["last_verified"]) == ("", ""))

    ws = openpyxl.load_workbook(xlsx)["Knowledgebase"]
    headers = {c.value: c.column for c in ws[1]}
    row = next(r for r in ws.iter_rows(min_row=2) if r[headers["ID"] - 1].value == edited["id"])
    check("clear blanks the changed row in xlsx",
          row[headers["Verified By"] - 1].value is None and row[headers["Last Verified"] - 1].value is None)

    # A summary edited without touching its row still marks that row changed.
    sum_base, sum_head = tmp / "sum_base", tmp / "sum_head"
    sum_base.mkdir()
    sum_head.mkdir()
    (sum_base / f"{untouched['id']}_Same.md").write_text("same\n", encoding="utf-8")
    (sum_head / f"{untouched['id']}_Same.md").write_text("same\n", encoding="utf-8")
    (sum_base / "abcd1234_Edited.md").write_text("old\n", encoding="utf-8")
    (sum_head / "abcd1234_Edited.md").write_text("new\n", encoding="utf-8")
    (sum_head / "ef567890_New.md").write_text("new\n", encoding="utf-8")
    check("a changed or new summary marks its row changed, an unchanged one does not",
          changed_summary_row_ids(sum_head, sum_base) == {"abcd1234", "ef567890"})

    shutil.rmtree(tmp)
    print("All checks passed." if not failures else f"{len(failures)} check(s) failed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
