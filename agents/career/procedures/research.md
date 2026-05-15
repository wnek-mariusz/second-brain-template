# Market Research Procedure

Research for market intelligence, compensation, company or role analysis.

## When this fires

- User is exploring a move, evaluating an offer, or planning skill development.
- Need to compare compensation packages.
- Need to analyze job-posting patterns, company hiring trends, or in-demand skills.
- Preparing for a negotiation and need external anchors.

## Output location

`data/career/research/YYYY-MM-DD-<topic>.md`.

Topic examples:

- `2026-04-15-director-of-product-comp-ranges-warsaw.md`
- `2026-04-20-negotiation-tactics-director-of-product.md`
- `2026-03-10-anthropic-hiring-patterns.md`

## Structure

Every research file should contain:

1. **Question** — what the user was trying to learn.
2. **Sources** — where the data came from (with links or citations).
3. **Findings** — the data, numbered or bulleted, with dates on time-sensitive figures.
4. **Interpretation** — what this means for the user's specific situation.
5. **Recommendation** — one or two concrete next steps.

## After writing

- Link from `data/career/career-context.md` under Active Recommendations or Signals to Monitor if the research warrants action.
- If the research changes the user's strategy, trigger a `strategy-update` (see `procedures/strategy-update.md`).

## Data discipline

- Always back compensation claims with data or clearly label as estimates.
- Note the date — compensation and market data ages fast.
- Prefer multiple sources over one authoritative-sounding source. Check for outlier bias (Blind posts skew high, LinkedIn titles skew aspirational).
- Distinguish "what the market pays" from "what this specific employer pays" — they are not the same.
