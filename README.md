# PDF Table Audit & Digital PDF-to-Excel Toolkit

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)
![Zero Dependencies](https://img.shields.io/badge/Audit%20CLI-Zero%20Dependencies-brightgreen.svg)

> **[Live 3-Page Extraction Report Demo](https://ljr545.github.io/batchdesk-pro/demos/pdf-extractor-report.html)** · **[Complete Digital PDF Table Extractor Python Kit ($7 on Payhip)](https://payhip.com/b/kDEIV)** · **[Hire Me on Fiverr ($15+)](https://www.fiverr.com/jinyonggu/extract-digital-pdf-tables-into-clean-excel-and-csv-files)**

## What's Inside This Repository (Free MIT Audit CLI)

Copying or exporting tables out of multi-page digital PDFs (statements, invoices, price lists) silently introduces four common bugs:
1. Stripped leading zeros (`0001` → `1`)
2. Duplicate invoice/order keys across page breaks
3. Non-numeric amount strings or blank cells
4. Formula-injection strings (`=`, `+`, `-`, `@`)

**`pdf_audit_preview.py`** is a zero-dependency Python 3 CLI that audits any CSV extracted from a PDF and outputs a clean JSON QA report before you hand the workbook to finance or operations:

```bash
python pdf_audit_preview.py extracted_rows.csv --key InvoiceNo --amount Amount --id-min-len 4

# Run unit tests
python -m unittest discover -s tests -v
```

## Need Full End-to-End Multi-Page Digital PDF Table Extraction?

- **Digital PDF Table Extractor to Clean Excel (Python Source Kit — $7 on Payhip / PayPal)**: https://payhip.com/b/kDEIV
  - Extracts multi-page ruled & pipe-separated tables from selectable digital PDFs (`pdfplumber`/`pypdf`)
  - Traces every row back to exact `source_page`, `table_index`, and `row_number`
  - Outputs a 4-sheet `.xlsx` workbook (`Summary`, `Clean_Data`, `Review_Queue`, `All_Rows`) + UTF-8-BOM CSV + interactive HTML audit report
  - *(Honest scope: selectable digital PDFs only; not scanned image OCR; requires Python 3.12+.)*
- **Done-For-You PDF-to-Excel Extraction on Fiverr (from $15)**: https://www.fiverr.com/jinyonggu/extract-digital-pdf-tables-into-clean-excel-and-csv-files
- **Read the Step-by-Step Audit Guide**: https://ljr545.github.io/batchdesk-pro/guides/extract-digital-pdf-tables-to-excel-audit.html
