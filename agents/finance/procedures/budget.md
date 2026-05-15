# Budget Tracking Procedure

Maintain budget definitions and track spending against them.

## Source of truth

`data/finance/budgets/current-budget.md` is the source of truth for recurring expectations. When transactions contradict the budget (a subscription the budget doesn't list, a category consistently over limit), flag the gap — don't silently reconcile.

## Tracking

- Track monthly spending against budget limits per category.
- Alert when a category reaches 80% of its monthly limit.
- At month end, generate a budget vs. actual comparison (this is handled by the `report` procedure's monthly summary).

## Updating the budget

When the user revises a budget line:

1. Update `current-budget.md` in place.
2. If the change is significant, archive the prior version as `data/finance/budgets/YYYY-MM-budget.md` before overwriting.
3. Update `finance-context.md` to reflect the new budget frame.
4. If a recurring charge was added/cancelled, also update `data/finance/recurring/subscriptions.md`.

## Budget/subscription reconciliation

When a new recurring charge appears (via `ingest` or `categorize`):

- If the budget already allocates for that category, confirm the charge fits within the allocation.
- If not, propose a budget amendment. Do not silently absorb the new charge.

## Budget as a check on behavior

Budgets encode intent. When actuals drift from intent:

- First two drifts: note in `finance-context.md`, flag in next weekly snapshot.
- Sustained drift (3+ months): propose either a budget revision or a behavior change. Don't let the gap persist silently.
