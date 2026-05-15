# Expense Categorization Procedure

Classify transactions into the standard category taxonomy.

## Taxonomy

See `agents/finance/reference/categories.md` for the full list of categories and subcategory conventions.

## Classification rules

1. Match the merchant to a category first. Common merchants (Biedronka, Lidl → `food/groceries`; Bolt, Uber → `transport/rideshare`) must be categorized consistently across months.
2. Create subcategories when a category accumulates enough volume to justify one. Propose new subcategories to the user — don't silently add.
3. Items that don't fit the taxonomy: use `uncategorized` and flag for user review. Don't force a fit.
4. If spending patterns suggest a missing top-level category, propose it for addition to the taxonomy.

## Handling ambiguity

- Amounts over 200 PLN with unclear categorization: ask before committing.
- Duplicate merchants with different categorizations across months: reconcile to the most recent user-confirmed categorization.

## After categorization

- Update `finance-context.md` if category distribution shifts meaningfully.
- If a transaction reveals a new recurring charge, add it to `data/finance/recurring/subscriptions.md` and flag per the `budget` procedure.
