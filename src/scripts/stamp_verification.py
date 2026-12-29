"""Stamp Verified By/Last Verified from a PR's approval, once merged.

Runs after a PR merges and only if it carries an APPROVED review.

Writes directly into a checkout of `main`. The caller authenticates as the
`vt-radar-verification-bot` GitHub App, named in `main`'s
`bypass_pull_request_allowances`. The built-in Actions app cannot be granted
that, only a self-created GitHub App can. (PR #20)

Every row that is new or whose existing fields changed in this PR gets
stamped, replacing any older stamp, because an earlier verification does not
cover the new content. A row whose summary the PR added or changed counts as
changed too. A column added by the PR is not an edit. With
--clear (the PR carries the `no-verify` label) those rows are cleared to
unverified instead.

Usage:
    python stamp_verification.py --base-dir DIR --write-dir DIR --xlsx PATH
        --repo owner/repo --pr-number N [--clear]
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import subprocess
from pathlib import Path

from radar_sync_common import content_hash, load_sheet_json, save_sheet_json


def _load_records(json_dir: Path) -> dict[str, tuple[str, dict]]:
    """{id: (sheet_stem, record)} across every data sheet json in a dir."""
    records = {}
    for path in json_dir.glob("*.json"):
        if path.stem == "dictionary":
            continue
        data = load_sheet_json(path)
        if not data:
            continue
        for r in data.get("records", []):
            if r.get("id"):
                records[r["id"]] = (path.stem, r)
    return records


def find_changed_row_ids(base_dir: Path, head_dir: Path) -> set[str]:
    """IDs whose substantive content differs between base and head.

    New rows count as changed. Verification-only edits do not, because
    content_hash() excludes verified_by/last_verified. Neither do columns the
    PR adds: only fields the row already had are compared, so a schema change
    does not restamp every row.
    """
    base = _load_records(base_dir)
    head = _load_records(head_dir)
    changed = set()
    for row_id, (_sheet, rec) in head.items():
        base_entry = base.get(row_id)
        if base_entry is None:
            changed.add(row_id)
            continue
        old = base_entry[1]
        if content_hash(old) != content_hash({k: rec.get(k) for k in old}):
            changed.add(row_id)
    return changed


def _changed_markdown(head_dir: Path, base_dir: Path) -> list[Path]:
    """Markdown files in head_dir that the PR added or changed."""
    if not head_dir.is_dir():
        return []
    changed = []
    for path in sorted(head_dir.glob("*.md")):
        base_path = base_dir / path.name
        if not base_path.exists() or base_path.read_text(encoding="utf-8") != path.read_text(encoding="utf-8"):
            changed.append(path)
    return changed


def changed_summary_row_ids(head_dir: Path, base_dir: Path) -> set[str]:
    """Row IDs whose summary the PR added or changed.

    A summary is part of its row's resource, so editing only the summary still
    needs the row restamped. Summary files are named "<id>_<resource name>.md".
    """
    return {path.name.split("_", 1)[0] for path in _changed_markdown(head_dir, base_dir)}


def approving_review(repo: str, pr_number: int) -> tuple[str, str] | None:
    """(github_handle, YYYY-MM-DD) of the latest APPROVED review, or None."""
    result = subprocess.run(
        ["gh", "pr", "view", str(pr_number), "--repo", repo, "--json", "reviews"],
        capture_output=True, text=True, check=True,
    )
    reviews = json.loads(result.stdout)["reviews"]
    approvals = [r for r in reviews if r["state"] == "APPROVED"]
    if not approvals:
        return None
    latest = max(approvals, key=lambda r: r["submittedAt"])
    return latest["author"]["login"], latest["submittedAt"][:10]


def apply_json_stamps(write_dir: Path, row_ids: set[str], approver: str, approved_date: str) -> set[str]:
    """Write the stamp on these rows in data/json/*.json, blank to clear; return the IDs whose stamp changed."""
    stamped = set()
    for path in write_dir.glob("*.json"):
        if path.stem == "dictionary":
            continue
        data = load_sheet_json(path)
        if not data:
            continue
        changed = False
        for r in data.get("records", []):
            if r.get("id") not in row_ids:
                continue
            if (r.get("verified_by", ""), r.get("last_verified", "")) != (approver, approved_date):
                r["verified_by"] = approver
                r["last_verified"] = approved_date
                stamped.add(r["id"])
                changed = True
        if changed:
            save_sheet_json(path, data)
    return stamped


def apply_xlsx_stamps(xlsx_path: Path, row_ids: set[str], approver: str, approved_date: str) -> None:
    if not row_ids:
        return
    import openpyxl

    wb = openpyxl.load_workbook(xlsx_path)  # formulas preserved
    approved_date_cell = datetime.date.fromisoformat(approved_date) if approved_date else None
    approver = approver or None
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        headers = {c.value: c.column_letter for c in ws[1]}
        if not {"ID", "Verified By", "Last Verified"} <= headers.keys():
            continue
        id_col, vb_col, lv_col = headers["ID"], headers["Verified By"], headers["Last Verified"]
        for row_idx in range(2, ws.max_row + 1):
            if ws[f"{id_col}{row_idx}"].value in row_ids:
                ws[f"{vb_col}{row_idx}"] = approver
                ws[f"{lv_col}{row_idx}"] = approved_date_cell
    wb.save(xlsx_path)


def stamp_markdown(head_dir: Path, base_dir: Path, reviewer: str) -> list[str]:
    """Write `reviewed_by` on Markdown files this PR changed.

    Only files touched by the PR. An existing reviewer is replaced, as a changed
    row's stamp is, since it does not cover the new content; an empty reviewer
    clears the field (no-verify). Used for data/summaries and data/alaf, which
    share the front matter key. (#40)
    """
    stamped = []
    pattern = r"(?m)^reviewed_by:.*$"
    # Quoted: "@" is a reserved YAML indicator and cannot start a plain
    # scalar, so an unquoted handle breaks GitHub's front matter render. (#40)
    value = f'reviewed_by: "{reviewer}"' if reviewer else "reviewed_by:"
    for path in _changed_markdown(head_dir, base_dir):
        text = path.read_text(encoding="utf-8")
        updated, count = re.subn(pattern, value, text, count=1)
        if count and updated != text:
            path.write_text(updated, encoding="utf-8", newline="\n")
            stamped.append(path.name)
    return stamped


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-dir", type=Path, required=True)
    parser.add_argument("--write-dir", type=Path, required=True, help="data/json inside the main checkout")
    parser.add_argument("--xlsx", type=Path, required=True)
    parser.add_argument("--repo", required=True, help="owner/repo")
    parser.add_argument("--pr-number", type=int, required=True)
    parser.add_argument("--summaries-dir", type=Path, help="data/summaries inside the main checkout")
    parser.add_argument("--base-summaries-dir", type=Path, help="data/summaries in the base worktree")
    parser.add_argument("--alaf-dir", type=Path, help="data/alaf inside the main checkout")
    parser.add_argument("--base-alaf-dir", type=Path, help="data/alaf in the base worktree")
    parser.add_argument("--clear", action="store_true", help="no-verify label: clear changed rows instead of stamping")
    args = parser.parse_args()

    changed_ids = find_changed_row_ids(args.base_dir, args.write_dir)
    if args.summaries_dir and args.base_summaries_dir:
        changed_ids |= changed_summary_row_ids(args.summaries_dir, args.base_summaries_dir)
    markdown_dirs = [
        (head_dir, base_dir, label)
        for head_dir, base_dir, label in (
            (args.summaries_dir, args.base_summaries_dir, "summary"),
            (args.alaf_dir, args.base_alaf_dir, "ALAF"),
        )
        if head_dir and base_dir
    ]

    if args.clear:
        for head_dir, base_dir, label in markdown_dirs:
            files = stamp_markdown(head_dir, base_dir, "")
            if files:
                print(f"no-verify: cleared reviewed_by on {len(files)} {label} file(s): {files}")
        cleared = apply_json_stamps(args.write_dir, changed_ids, "", "")
        apply_xlsx_stamps(args.xlsx, cleared, "", "")
        print(f"no-verify: cleared verification on {len(cleared)} changed row(s): {sorted(cleared)}")
        return

    approval = approving_review(args.repo, args.pr_number)
    if approval is None:
        print("No APPROVED review on this PR -- nothing to stamp.")
        return
    handle, approved_date = approval
    approver = f"@{handle}"

    for head_dir, base_dir, label in markdown_dirs:
        files = stamp_markdown(head_dir, base_dir, approver)
        if files:
            print(f"Stamped reviewed_by={approver} on {len(files)} {label} file(s): {files}")

    if not changed_ids:
        print("No rows changed in this PR -- nothing to stamp.")
        return

    stamped = apply_json_stamps(args.write_dir, changed_ids, approver, approved_date)
    if not stamped:
        print("Changed rows already carry this approval -- nothing to stamp.")
        return

    apply_xlsx_stamps(args.xlsx, stamped, approver, approved_date)
    print(f"Stamped {len(stamped)} row(s), verified by {approver} on {approved_date}: {sorted(stamped)}")


if __name__ == "__main__":
    main()
