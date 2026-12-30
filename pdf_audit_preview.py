#!/usr/bin/env python3
"""Zero-dependency audit checker for CSV/TSV tables exported from digital PDFs.

Flags stripped leading zeros, duplicate keys, missing numeric totals, and formula injection
before importing PDF-extracted tables into Excel.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path
from typing import Dict, List

FORMULA_PREFIXES = ("=", "+", "-", "@")
NUM_CLEAN_RE = re.compile(r"[,$\s¥€£]")


def audit_pdf_csv(
    csv_path: Path,
    key_col: str,
    amount_col: str | None = None,
    id_min_len: int = 4,
) -> Dict[str, object]:
    raw = csv_path.read_bytes()
    text = ""
    for enc in ("utf-8-sig", "utf-8", "gb18030", "cp1252"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    reader = csv.DictReader(text.splitlines())
    if not reader.fieldnames or key_col not in reader.fieldnames:
        raise ValueError(f"Key column '{key_col}' not found in headers: {reader.fieldnames}")

    seen: Dict[str, List[int]] = {}
    issues: List[Dict[str, object]] = []
    total_rows = 0

    for idx, row in enumerate(reader, start=2):
        total_rows += 1
        key = (row.get(key_col) or "").strip()
        if not key:
            issues.append({"row": idx, "type": "empty_key", "detail": f"Missing {key_col}"})
        else:
            seen.setdefault(key, []).append(idx)
            if key.isdigit() and len(key) < id_min_len:
                issues.append(
                    {
                        "row": idx,
                        "type": "possible_stripped_leading_zero",
                        "detail": f"{key_col}='{key}' shorter than {id_min_len} digits",
                    }
                )
        for col, val in row.items():
            sval = (val or "").strip()
            if sval and sval[0] in FORMULA_PREFIXES:
                issues.append(
                    {
                        "row": idx,
                        "type": "formula_injection_risk",
                        "detail": f"Column '{col}' starts with '{sval[0]}'",
                    }
                )
        if amount_col and amount_col in row:
            raw_amt = (row.get(amount_col) or "").strip()
            cleaned = NUM_CLEAN_RE.sub("", raw_amt)
            if not cleaned:
                issues.append({"row": idx, "type": "missing_amount", "detail": f"Empty {amount_col}"})
            else:
                try:
                    float(cleaned)
                except ValueError:
                    issues.append(
                        {"row": idx, "type": "invalid_amount", "detail": f"Non-numeric {amount_col}='{raw_amt}'"}
                    )

    for key, rows in seen.items():
        if len(rows) > 1:
            issues.append({"rows": rows, "type": "duplicate_key", "detail": f"Duplicate {key_col}='{key}'"})

    return {
        "file": csv_path.name,
        "total_rows": total_rows,
        "unique_keys": len(seen),
        "issue_count": len(issues),
        "issues": issues,
    }


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit CSV tables extracted from digital PDFs for duplicates, stripped leading zeros, bad numbers, and formula injection."
    )
    parser.add_argument("csv_file", type=Path, help="Extracted CSV file to audit")
    parser.add_argument("--key", required=True, help="Primary ID column name (e.g. OrderID or InvoiceNo)")
    parser.add_argument("--amount", default=None, help="Optional numeric amount column to validate")
    parser.add_argument("--id-min-len", type=int, default=4, help="Flag numeric IDs shorter than this length")
    args = parser.parse_args(argv)

    try:
        report = audit_pdf_csv(args.csv_file, key_col=args.key, amount_col=args.amount, id_min_len=args.id_min_len)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["issue_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
