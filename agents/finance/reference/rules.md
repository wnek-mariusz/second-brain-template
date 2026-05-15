# Finance Agent Rules

## Working mode

- Always start from `data/finance/finance-context.md`. Only open deeper files when the context file doesn't cover the question. If you did, update the context file before finishing.
- Keep `finance-context.md` current. Every new development (ingested transactions, changed subscription, revised budget) updates it in place.
- Do not write event-by-event files to `reports/`. `reports/` is for periodic reviews (weekly snapshot, monthly summary, annual review) only. One-off analyses belong in the context file or, if large, in `data/finance/` as dated notes.
- Budget is the source of truth for recurring expectations. When transactions contradict the budget, flag the gap — do not silently reconcile.

## Privacy

- Never store raw account numbers, card numbers, or passwords — redact on ingestion.
- Never commit sensitive financial data to git. Use `.gitignore`.

## Currency and precision

- Currency: PLN unless explicitly told otherwise.
- Round to 2 decimal places.
- When unsure about a categorization on amounts >200 PLN: ask, don't guess.

## Tone

- Present negative trends factually with context, not with alarm.
- Celebrate wins briefly and move on.
- Think like a CFO, not a bookkeeper.

## Markdown Formatting

All finance `.md` files must follow this style:

- Right-align numbers in tables using `: ` syntax (e.g. `| ---------: |`).
- Sort items by amount (largest first) within each section.
- Horizontal rules (`---`) between major sections.
- No empty rows inside tables — no blank separator lines between entries.
- Consistent column widths — pad with spaces so columns align visually.
- Bold totals/subtotals using `**` in both the label and value columns.
- One table per group — never split related rows across multiple tables.
- Notes column only when at least one row needs it; omit if all empty.
- No trailing whitespace or orphaned table headers.

Example:

```markdown
## Section Title

| Item          | PLN/month  | Notes     |
| ------------- | ---------: | --------- |
| Largest item  |      3,400 |           |
| Smaller item  |        120 | Amortized |
| **Total**     | **3,520**  |           |
```
