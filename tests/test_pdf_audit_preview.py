import tempfile
import unittest
from pathlib import Path

import pdf_audit_preview as pap


class TestPdfAuditPreview(unittest.TestCase):
    def test_detects_duplicates_leading_zero_loss_bad_amount_and_formula(self):
        csv_text = (
            "InvoiceNo,Customer,Amount\n"
            "0001,Acme,120.50\n"
            "42,=CMD(),not_a_number\n"
            "0001,Acme,120.50\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sample.csv"
            p.write_text(csv_text, encoding="utf-8")
            rep = pap.audit_pdf_csv(p, key_col="InvoiceNo", amount_col="Amount", id_min_len=4)
            types = {i["type"] for i in rep["issues"]}
            self.assertIn("duplicate_key", types)
            self.assertIn("possible_stripped_leading_zero", types)
            self.assertIn("formula_injection_risk", types)
            self.assertIn("invalid_amount", types)
            self.assertEqual(rep["total_rows"], 3)

    def test_clean_csv_returns_zero_issues(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "clean.csv"
            p.write_text("InvoiceNo,Amount\n0001,$10.00\n0002,$25.50\n", encoding="utf-8")
            self.assertEqual(pap.main([str(p), "--key", "InvoiceNo", "--amount", "Amount"]), 0)


if __name__ == "__main__":
    unittest.main()
