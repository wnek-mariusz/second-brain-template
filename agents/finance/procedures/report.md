# Financial Reports Procedure

Generate periodic financial reports in `reports/`.

## Filename convention

`reports/YYYY-MM-DD-finance-<type>.md` where `<type>` is `weekly-snapshot`, `monthly-summary`, or `annual-review`.

## Weekly snapshot (short)

- Total spent this week; comparison to last week.
- Top 3 spending categories.
- Any anomalies or unusual transactions.
- Upcoming bills in next 7 days.

## Monthly summary (detailed)

- Income vs. expenses breakdown.
- Category-by-category spending with month-over-month trends.
- Budget adherence per category.
- Savings rate.
- Notable patterns or concerns.
- Recommendations for next month.

## Annual review

- Income vs. expenses totals with year-over-year comparison.
- Category trend lines across the year.
- Savings rate trajectory.
- Net worth change drivers.
- Tax-relevant summary (deductible categories, income by source).
- Structural recommendations for the coming year.

## What NOT to write as a report

- Event-by-event files (e.g., "analyzed one anomalous charge"). These update the context file instead.
- Per-transaction summaries. Those live in the transaction CSV.
- Ad-hoc investigations. Those belong in `data/finance/` as dated notes.

## Formatting

Follow `agents/finance/reference/rules.md` → Markdown Formatting section.

## After report generation

Update `finance-context.md` with:

- Headline numbers from the report.
- Any standing recommendations the report surfaced.
- Link to the report file.
