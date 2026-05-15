# Expense Category Taxonomy

Standard categories. Create subcategories as needed. Propose new top-level categories to the user before adding.

| Category      | Examples                                                 |
|---------------|----------------------------------------------------------|
| Housing       | Rent, mortgage, utilities, insurance, maintenance        |
| Food          | Groceries, restaurants, delivery, coffee                 |
| Transport     | Gas, public transit, rideshare, parking, car maintenance |
| Health        | Insurance, prescriptions, doctor visits, gym             |
| Income        | Salary, freelance, investments, refunds                  |
| Subscriptions | Software, streaming, memberships                         |
| Shopping      | Clothing, electronics, household items                   |
| Education     | Courses, books, certifications                           |
| Personal      | Haircuts, gifts, hobbies                                 |
| Savings       | Transfers to savings, investments, retirement            |
| Debt          | Loan payments, credit card payments                      |
| Uncategorized | Needs user input to classify                             |

## Subcategory conventions

- Lowercase kebab-case: `food/groceries`, `transport/rideshare`.
- Use slash to separate category from subcategory in the CSV `category`/`subcategory` columns.
- Subcategories only when a category has enough volume to warrant one — don't over-segment.

## Active subcategories in use

This section is intentionally empty in the template. As you classify transactions over time, add the subcategories that emerge in your own data here, with short notes on naming rules or known traps (e.g. "P2P transfers labelled `X` are recurring cleaning payments, not childcare — do not auto-classify").
