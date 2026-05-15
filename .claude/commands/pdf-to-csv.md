# PDF Bank Statement to CSV

Convert Alior Bank PDF statements to structured CSV files using the `tools/pdf-to-csv.py` script.

## Usage

Run the converter on PDF files in the agent inbox or any directory:

```bash
# Single file
python3 tools/pdf-to-csv.py agent-inbox/Account_Statement.pdf

# All PDFs in a directory, output to transactions folder
python3 tools/pdf-to-csv.py agent-inbox/ -o data/finance/transactions/

# All PDFs merged into one CSV, with individual files too
python3 tools/pdf-to-csv.py agent-inbox/ -o data/finance/transactions/ --merge

# Custom merged output filename
python3 tools/pdf-to-csv.py agent-inbox/ -o data/finance/transactions/ --merge --merge-output alior-all.csv
```

## Output Format

CSV with columns: `date, booking_date, type, amount, balance, description`

- Dates in `YYYY-MM-DD` format
- Amounts as decimals (negative for debits)
- Account numbers and card numbers are automatically redacted
- Transactions are deduplicated when merging

## When to Use

- New PDF bank statements appear in `agent-inbox/` or `inbox/`
- User asks to process or import bank statements
- Finance Agent needs to ingest Alior Bank data

## Notes

- Requires PyMuPDF (`fitz`) — already installed
- Currently supports Alior Bank statement format
- The script handles non-breaking spaces and Polish number formatting
