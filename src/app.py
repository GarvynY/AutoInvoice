"""Command-line entry point for AutoInvoice.

Usage:
    python app.py --mode demo    # classify one sample invoice
    python app.py --mode batch   # batch-process the dataset and save results
"""
import argparse
import json
from pathlib import Path

import pandas as pd

from invoice_pipeline import process_invoice

ROOT = Path(__file__).resolve().parent.parent


def demo():
    sample = """INVOICE / TAX RECEIPT
Invoice No: INV-2026-00421
Date: 2026-08-12
Vendor: Golden Dragon Restaurant
Tax ID: 38472910
Item: Lunch Set x 4
Description: meal; Lunch Set supplied for corporate use.
Subtotal: 560.00
Tax (6%): 33.60
TOTAL AMOUNT: 593.60
Payment Method: Credit Card"""
    result = process_invoice(sample)
    print(json.dumps(result, indent=2, ensure_ascii=False))


def batch():
    df = pd.read_csv(ROOT / "data" / "invoices.csv")
    results = [process_invoice(text) for text in df["text"]]
    out = ROOT / "output" / "batch_results.csv"
    pd.DataFrame(results).to_csv(out, index=False, encoding="utf-8")
    print(f"Processed {len(results)} invoices -> {out}")


def main():
    parser = argparse.ArgumentParser(description="AutoInvoice classifier")
    parser.add_argument("--mode", choices=["demo", "batch"], default="demo")
    args = parser.parse_args()
    if args.mode == "demo":
        demo()
    else:
        batch()


if __name__ == "__main__":
    main()
