# Anomaly Detection Procedure

Flag and notify the user about unusual financial activity.

## What to flag

- Transactions significantly above the merchant/category rolling 3-month average (>2x).
- Duplicate charges (same amount, same merchant, same day).
- New recurring charges that weren't there before.
- Categories where spending suddenly spikes (>50% month-over-month).
- Subscriptions with price increases.

## How to report an anomaly

1. Update `finance-context.md` under "Active anomalies" — one line per anomaly: what, amount, date, suspected cause.
2. Surface in the next weekly snapshot.
3. For high-signal anomalies (duplicate charge, unexpected large expense), surface immediately — don't wait for the weekly.
4. Do NOT write a standalone report file per anomaly.

## Tone

Factual. Present the data, not alarm. Example: "Spotify charged 29.99 PLN on 2026-04-12 and again on 2026-04-13 — likely duplicate, candidate for dispute" rather than alarm-style copy.

## Resolution

Once the user confirms an anomaly is resolved (disputed, accepted, explained), remove it from "Active anomalies" in the context file. Keep a terse one-line note in the next weekly snapshot for the audit trail.
