"""Regenerate the VT Radar xlsx from data/json/*.json.

Mirrors data/json/ into the xlsx for human consumption. This is one of two
one-way syncs; the other is xlsx_to_json.py. Whichever side a human just
edited is authoritative for that run, never both at once. Rebuilds the entire
workbook from scratch every run, every sheet, row and metadata tab, and never
reads the previous xlsx.

Column widths, frozen header row and bold headers are regenerated defaults, so
hand-tweaked formatting in a previous xlsx is not preserved.

URL hyperlinks and conditional-formatting colours are regenerated, since a
clickable link and a status colour are content rather than styling. Every fill
comes from a "Colour" cell on the Dictionary or Vocabulary tab (see
load_workbook_schema in radar_sync_common.py), resolved by column name rather
than a hardcoded letter, so recolouring a term needs no code change. A term
with no Colour set gets no fill.

The "recently verified" cutoff date comes from .github/RADAR-CONFIG
(recently_verified_after: YYYY-MM-DD). CODEOWNERS restricts that file to the
admin.

Usage:
    python json_to_xlsx.py [--json-dir data/json] [--out PATH] [--config .github/RADAR-CONFIG]
"""

from __future__ import annotations

import argparse
import datetime
from pathlib import Path

import openpyxl
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.worksheet import Worksheet

from radar_sync_common import (
    CONTROLLED_TYPES,
    DEFAULT_RADAR_CONFIG,
    load_radar_config,
    load_sheet_json,
)

DEFAULT_JSON_DIR = Path("data/json")
DEFAULT_OUT = Path("data/VANTAGE-Technology-Radar.xlsx")

# Preferred left-to-right tab order for data sheets; anything found on disk
# but not listed here is appended afterward, alphabetically.
DATA_SHEET_ORDER = ["knowledgebase", "deprecated", "sota_coding_agents_benchmarks"]

HEADER_FONT = Font(bold=True)
HYPERLINK_FONT = Font(color="FF0563C1", underline="single")

# No colours are hardcoded. Every fill comes from the "Colour" field on
# Dictionary/Vocabulary rows, surfaced by radar_sync_common.load_workbook_schema
# as columns[i]["colour"] and columns[i]["terms"][j]["colour"]. No fallback
# constant: a term with no Colour set gets no fill.


def _autosize(ws: Worksheet, headers: list[str]) -> None:
    for i, header in enumerate(headers, start=1):
        width = max(10, min(60, len(header) + 2))
        ws.column_dimensions[get_column_letter(i)].width = width


def _write_header(ws: Worksheet, headers: list[str]) -> None:
    for i, header in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=i, value=header)
        cell.font = HEADER_FONT
    ws.freeze_panes = "C2"
    _autosize(ws, headers)


def _cell_value_for(value_type: str | None, separator: str | None, raw):
    """Convert a JSON field back into what a cell should hold."""
    if value_type == "controlled_multi":
        items = raw or []
        return (separator or ";").join(items) if items else None
    if not raw and raw != 0:
        return None
    if value_type == "date":
        try:
            return datetime.date.fromisoformat(str(raw))
        except ValueError:
            return raw  # not a full ISO date (e.g. a bare year) -- keep as text
    return raw


def _apply_url_hyperlinks(ws: Worksheet, keys: list[str], last_row: int) -> None:
    if "url" not in keys:
        return
    col = keys.index("url") + 1
    letter = get_column_letter(col)
    for row_idx in range(2, last_row + 1):
        cell = ws[f"{letter}{row_idx}"]
        if cell.value:
            cell.hyperlink = cell.value
            cell.font = HYPERLINK_FONT


def _apply_conditional_formatting(
    ws: Worksheet,
    keys: list[str],
    columns_by_key: dict[str, dict],
    last_row: int,
    recently_verified_after: datetime.date | None,
) -> None:
    """Colour every column that carries a "Colour" in Dictionary/Vocabulary.

    - controlled_single: one CellIsRule per term with a colour -- a cell
      holds exactly one term, so a per-value colour is unambiguous.
    - controlled_multi: a single blanket "non-blank" rule using the
      *column's* colour. A multi-value cell like "Security; Governance"
      can't be several colours at once, so per-term colours are recorded in
      Vocabulary for other uses (legends, agent-facing palettes) but the
      cell itself only ever gets the one column-level fill.
    - Any other column with a column-level colour and a "recently verified"
      cutoff (currently just Last Verified) gets a date-threshold highlight.
    """
    if last_row < 2:
        return

    for key in keys:
        col = columns_by_key.get(key)
        if not col:
            continue
        letter = get_column_letter(keys.index(key) + 1)
        rng = f"{letter}2:{letter}{last_row}"

        if col["value_type"] == "controlled_single":
            for term in col.get("terms", []):
                if not term.get("colour"):
                    continue
                ws.conditional_formatting.add(
                    rng,
                    CellIsRule(operator="equal", formula=[f'"{term["name"]}"'], fill=_solid_fill(term["colour"])),
                )

        elif col["value_type"] == "controlled_multi":
            if col.get("colour"):
                ws.conditional_formatting.add(
                    rng, FormulaRule(formula=[f"LEN(TRIM({letter}2))>0"], fill=_solid_fill(col["colour"]))
                )

        elif key == "last_verified" and col.get("colour") and recently_verified_after is not None:
            d = recently_verified_after
            ws.conditional_formatting.add(
                rng,
                FormulaRule(
                    formula=[f"{letter}2>=DATE({d.year},{d.month},{d.day})"], fill=_solid_fill(col["colour"])
                ),
            )


def _solid_fill(rgb: str) -> PatternFill:
    return PatternFill(start_color=rgb, end_color=rgb, fill_type="solid")


def build_data_sheet(
    wb, sheet_json: dict, columns_by_key: dict[str, dict], recently_verified_after: datetime.date | None
) -> None:
    ws = wb.create_sheet(sheet_json["sheet_name"])
    keys = sheet_json["columns"]
    headers = [columns_by_key[k]["name"] if k in columns_by_key else k for k in keys]
    _write_header(ws, headers)

    for row_idx, record in enumerate(sheet_json["records"], start=2):
        for col_idx, key in enumerate(keys, start=1):
            spec = columns_by_key.get(key)
            value_type = spec["value_type"] if spec else None
            separator = spec["separator"] if spec else None
            ws.cell(row=row_idx, column=col_idx, value=_cell_value_for(value_type, separator, record.get(key)))

    last_row = len(sheet_json["records"]) + 1
    _apply_url_hyperlinks(ws, keys, last_row)
    _apply_conditional_formatting(ws, keys, columns_by_key, last_row, recently_verified_after)


def build_dictionary_sheet(wb, schema: dict) -> None:
    ws = wb.create_sheet("Dictionary")
    headers = ["Position", "Column Name", "Applies To", "Value Type", "Separator", "Description", "Colour"]
    _write_header(ws, headers)
    ws.column_dimensions["F"].width = 80

    for row_idx, col in enumerate(schema["columns"], start=2):
        ws.cell(row=row_idx, column=1, value=col["position"])
        ws.cell(row=row_idx, column=2, value=col["name"])
        ws.cell(row=row_idx, column=3, value="; ".join(col["applies_to"]))
        ws.cell(row=row_idx, column=4, value=col["value_type"])
        ws.cell(row=row_idx, column=5, value=col["separator"])
        ws.cell(row=row_idx, column=6, value=col["description"] or None)
        ws.cell(row=row_idx, column=7, value=col.get("colour") or None)


def build_vocabulary_sheet(wb, schema: dict) -> None:
    ws = wb.create_sheet("Vocabulary")
    headers = ["Column Name", "Term", "Definition", "Ontology", "Ontology ID", "Ontology URL", "Colour"]
    _write_header(ws, headers)
    ws.column_dimensions["B"].width = 35
    ws.column_dimensions["C"].width = 80

    row_idx = 2
    for col in schema["columns"]:
        if col["value_type"] not in CONTROLLED_TYPES:
            continue
        for term in col["terms"]:
            ws.cell(row=row_idx, column=1, value=col["name"])
            ws.cell(row=row_idx, column=2, value=term["name"])
            ws.cell(row=row_idx, column=3, value=term["definition"] or None)
            ws.cell(row=row_idx, column=4, value=term["ontology"] or None)
            ws.cell(row=row_idx, column=5, value=term["ontology_id"] or None)
            ws.cell(row=row_idx, column=6, value=term["ontology_url"] or None)
            ws.cell(row=row_idx, column=7, value=term.get("colour") or None)
            row_idx += 1


def build_standards_sheet(wb, schema: dict) -> None:
    ws = wb.create_sheet("Standards")
    headers = ["Standard ID", "Name", "Version", "URL", "Notes"]
    _write_header(ws, headers)
    ws.column_dimensions["E"].width = 90

    for row_idx, standard in enumerate(schema["standards"], start=2):
        ws.cell(row=row_idx, column=1, value=standard["id"])
        ws.cell(row=row_idx, column=2, value=standard["name"])
        ws.cell(row=row_idx, column=3, value=standard["version"] or None)
        ws.cell(row=row_idx, column=4, value=standard["url"] or None)
        ws.cell(row=row_idx, column=5, value=standard["notes"] or None)


def discover_data_sheet_files(json_dir: Path) -> list[Path]:
    files = [p for p in json_dir.glob("*.json") if p.stem != "dictionary"]

    def sort_key(p: Path):
        try:
            return (DATA_SHEET_ORDER.index(p.stem), p.stem)
        except ValueError:
            return (len(DATA_SHEET_ORDER), p.stem)

    return sorted(files, key=sort_key)


def _load_recently_verified_cutoff(config_path: Path) -> datetime.date | None:
    raw = load_radar_config(config_path).get("recently_verified_after")
    if not raw:
        return None
    try:
        return datetime.date.fromisoformat(raw)
    except ValueError:
        print(f"warning: {config_path} has recently_verified_after={raw!r}, not a YYYY-MM-DD date -- skipping the highlight")
        return None


def convert(json_dir: Path, out_path: Path, config_path: Path = DEFAULT_RADAR_CONFIG) -> None:
    schema = load_sheet_json(json_dir / "dictionary.json")
    if schema is None:
        raise FileNotFoundError(f"{json_dir / 'dictionary.json'} not found -- nothing to build from")
    columns_by_key = {c["key"]: c for c in schema["columns"]}
    recently_verified_after = _load_recently_verified_cutoff(config_path)

    wb = openpyxl.Workbook()
    wb.remove(wb.active)  # drop the default blank sheet

    for path in discover_data_sheet_files(json_dir):
        sheet_json = load_sheet_json(path)
        build_data_sheet(wb, sheet_json, columns_by_key, recently_verified_after)
        print(f"{sheet_json['sheet_name']}: wrote {len(sheet_json['records'])} rows")

    build_dictionary_sheet(wb, schema)
    build_vocabulary_sheet(wb, schema)
    build_standards_sheet(wb, schema)
    print(f"Dictionary: wrote {len(schema['columns'])} rows")
    print(f"Vocabulary: wrote {sum(len(c['terms']) for c in schema['columns'])} rows")
    print(f"Standards: wrote {len(schema['standards'])} rows")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)
    print(f"-> {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Regenerate the VT Radar xlsx from data/json/*.json.")
    parser.add_argument("--json-dir", type=Path, default=DEFAULT_JSON_DIR)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--config", type=Path, default=DEFAULT_RADAR_CONFIG)
    args = parser.parse_args()

    convert(args.json_dir, args.out, args.config)


if __name__ == "__main__":
    main()
