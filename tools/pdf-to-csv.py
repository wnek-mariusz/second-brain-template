#!/usr/bin/env python3
"""
Bank statement PDF to CSV converter.
Uses PyMuPDF (fitz) to extract transactions from Alior Bank PDF statements.

Usage:
    python3 tools/pdf-to-csv.py agent-inbox/Account_Statement.pdf
    python3 tools/pdf-to-csv.py agent-inbox/ -o data/finance/transactions/ --merge
"""

import fitz
import csv
import re
import sys
from pathlib import Path


DATE_PATTERN = re.compile(r"^\d{4}\.\d{2}\.\d{2}$")
AMOUNT_PATTERN = re.compile(r"^-?[\d\s]+,\d{2}$")
FOOTER_MARKER = "Infolinia Alior Banku"
TX_SECTION_MARKER = "KWOTA"  # Last column header before transactions start
ACCOUNT_RE = re.compile(r"\d{2}\s?\d{4}\s?\d{4}\s?\d{4}\s?\d{4}\s?\d{4}\s?\d{4}")
CARD_RE = re.compile(r"\d{4}\s?XXXX\s?XXXX\s?\d{4}")


def normalize(s):
    """Replace non-breaking spaces and other Unicode whitespace with regular space."""
    return s.replace("\u00a0", " ").replace("\u202f", " ").strip()


def parse_amount(s):
    """'−1 234,56' -> -1234.56"""
    s = normalize(s)
    return float(s.replace("\u2212", "-").replace(" ", "").replace(",", "."))


def redact(desc):
    desc = ACCOUNT_RE.sub("[REDACTED_ACCT]", desc)
    desc = CARD_RE.sub("[REDACTED_CARD]", desc)
    return desc.strip()


def is_page_num_line(line):
    return bool(re.match(r"^\d+\s*$", line)) or bool(re.match(r"^\d+\s+z\s*$", line))


def extract_period(text):
    m = re.search(r"(\d{4}\.\d{2}\.\d{2})\s*-\s*(\d{4}\.\d{2}\.\d{2})", text)
    if m:
        return m.group(1).replace(".", "-"), m.group(2).replace(".", "-")
    return None, None


def find_tx_start(lines):
    """Find the line index where the transaction section begins (after KWOTA header)."""
    for i, line in enumerate(lines):
        if TX_SECTION_MARKER in line:
            return i + 1
    # Fallback for continuation pages: find first date after page header
    for i, line in enumerate(lines):
        if DATE_PATTERN.match(normalize(line)):
            # Make sure it's not a period range like "2025.01.01 - 2025.01.31"
            if " - " not in lines[i] if i < len(lines) else True:
                return i
    return 0


def next_nonblank(lines, i):
    while i < len(lines) and not normalize(lines[i]):
        i += 1
    return i


def extract_transactions(text):
    lines = text.split("\n")
    start = find_tx_start(lines)
    transactions = []
    i = start

    while i < len(lines):
        line = normalize(lines[i])

        if not line or FOOTER_MARKER in line or is_page_num_line(line):
            i += 1
            continue

        # Transaction starts with an operation date
        if not DATE_PATTERN.match(line):
            i += 1
            continue

        op_date = line.replace(".", "-")
        i += 1

        # Booking date
        i = next_nonblank(lines, i)
        booking_date = op_date
        if i < len(lines) and DATE_PATTERN.match(normalize(lines[i])):
            booking_date = normalize(lines[i]).replace(".", "-")
            i += 1

        # Operation type (e.g. PRZELEW KRAJOWY, BLIK, TRANSAKCJA KARTĄ)
        i = next_nonblank(lines, i)
        op_type = ""
        if i < len(lines):
            candidate = normalize(lines[i])
            if candidate and not AMOUNT_PATTERN.match(candidate) and not DATE_PATTERN.match(candidate):
                op_type = candidate
                i += 1

        # Amount
        i = next_nonblank(lines, i)
        amount = None
        if i < len(lines) and AMOUNT_PATTERN.match(normalize(lines[i])):
            amount = parse_amount(lines[i])
            i += 1

        # Balance
        i = next_nonblank(lines, i)
        balance = None
        if i < len(lines) and AMOUNT_PATTERN.match(normalize(lines[i])):
            balance = parse_amount(lines[i])
            i += 1

        # Description detail lines until next date or footer
        desc_parts = []
        while i < len(lines):
            ln = normalize(lines[i])
            if not ln:
                i += 1
                continue
            if DATE_PATTERN.match(ln) or FOOTER_MARKER in ln:
                break
            if is_page_num_line(ln):
                i += 1
                continue
            desc_parts.append(ln)
            i += 1

        if amount is not None:
            transactions.append({
                "date": op_date,
                "booking_date": booking_date,
                "type": op_type,
                "amount": amount,
                "balance": balance,
                "description": redact(" ".join(desc_parts)),
            })

    return transactions


def convert_pdf(pdf_path, output_path=None):
    doc = fitz.open(str(pdf_path))
    all_tx = []
    period_start = period_end = None

    for page in doc:
        text = page.get_text()
        if period_start is None:
            period_start, period_end = extract_period(text)
        all_tx.extend(extract_transactions(text))

    doc.close()

    if not output_path:
        output_path = str(Path(pdf_path).with_suffix(".csv"))

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "booking_date", "type", "amount", "balance", "description"])
        for tx in all_tx:
            w.writerow([
                tx["date"],
                tx["booking_date"],
                tx["type"],
                f"{tx['amount']:.2f}",
                f"{tx['balance']:.2f}" if tx["balance"] is not None else "",
                tx["description"],
            ])

    return {
        "file": str(pdf_path),
        "transactions": len(all_tx),
        "period_start": period_start,
        "period_end": period_end,
        "output": output_path,
    }


def merge_csvs(csv_paths, output_path):
    """Merge multiple CSVs, deduplicate, sort by date."""
    all_rows = []
    for p in csv_paths:
        with open(p, "r", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                all_rows.append(row)

    all_rows.sort(key=lambda r: (r["date"], r["amount"]))

    seen = set()
    unique = []
    for row in all_rows:
        key = (row["date"], row["booking_date"], row["amount"], row["type"], row["description"][:60])
        if key not in seen:
            seen.add(key)
            unique.append(row)

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["date", "booking_date", "type", "amount", "balance", "description"])
        w.writeheader()
        w.writerows(unique)

    return len(unique)


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Convert Alior Bank PDF statements to CSV")
    parser.add_argument("input", nargs="+", help="PDF file(s) or directory containing PDFs")
    parser.add_argument("-o", "--output-dir", help="Output directory for CSVs")
    parser.add_argument("--merge", action="store_true", help="Also produce a single merged CSV")
    parser.add_argument("--merge-output", default="all-alior-transactions.csv",
                        help="Filename for merged output (default: all-alior-transactions.csv)")
    args = parser.parse_args()

    pdf_files = []
    for path in args.input:
        p = Path(path)
        if p.is_dir():
            pdf_files.extend(sorted(p.glob("*.pdf")))
        elif p.is_file() and p.suffix.lower() == ".pdf":
            pdf_files.append(p)

    if not pdf_files:
        print("No PDF files found.")
        sys.exit(1)

    output_dir = Path(args.output_dir) if args.output_dir else None
    csv_outputs = []

    for pdf in pdf_files:
        out = str(output_dir / pdf.with_suffix(".csv").name) if output_dir else None
        result = convert_pdf(str(pdf), out)
        csv_outputs.append(result["output"])
        print(f"  {pdf.name}: {result['transactions']} transactions "
              f"({result['period_start']} to {result['period_end']}) -> {result['output']}")

    if args.merge and len(csv_outputs) > 1:
        merge_path = str(output_dir / args.merge_output) if output_dir else args.merge_output
        count = merge_csvs(csv_outputs, merge_path)
        print(f"\n  Merged: {count} unique transactions -> {merge_path}")


if __name__ == "__main__":
    main()
