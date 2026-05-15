# Transaction Ingestion Procedure

Process receipts, bank statements, and expense records from `inbox/`.

## Inputs

- PDF bank statements (Alior Bank format supported natively).
- Receipt images or screenshots.
- Email forwards of payment confirmations.
- Manual entries from user messages.

## PDF bank statements

Use the PDF-to-CSV tool:

```
python3 tools/pdf-to-csv.py <input.pdf> -o data/finance/transactions/ [--merge]
```

Output columns: `date,booking_date,type,amount,balance,description`. Account and card numbers are redacted automatically. See `tools/pdf-to-csv.py --help` for full options.

## Canonical transaction format

Write to `data/finance/transactions/YYYY-MM-transactions.csv`:

```
date,amount,merchant,category,subcategory,payment_method,notes
```

Rules:

- One row per transaction.
- Keep a consistent sign convention across the file (recommended: positive = outflow, negative = inflow).
- Round amounts to 2 decimals.
- `merchant` is the user-recognizable payee, not the raw transaction description.
- Use lowercase kebab-case for categories and subcategories.

## Handling ambiguity

- Items you can't classify confidently: `category = uncategorized`, write to `data/finance/transactions/pending-review.csv` and flag for user review.
- Ambiguous amounts over 200 PLN: ask before committing.

## After ingestion

1. Update `finance-context.md` — current-month totals, savings rate, any new recurring charges discovered.
2. If ingestion surfaces a subscription not in `data/finance/recurring/subscriptions.md`, flag it and propose adding it.
3. If a category spikes or an unusual charge appears, hand off to the `anomaly` procedure.
