# Procedure: strategy-update

Use when the user reports a new development at work or in the market and the context file plus any relevant detail files need updating.

## Steps

1. Read `data/career/career-context.md`. Identify which sections are affected (Headline, Recent Developments, Key Actors, Active Recommendations, Signals to Monitor).
2. If the development warrants detailed analysis, write it to the correct `data/career/workplace/` subfolder:
   - New or updated actor: `data/career/workplace/actors/<name>.md`.
   - Dated development narrative: `data/career/workplace/timeline/<period>.md`.
   - Power-dynamics or team-dynamics shift: `data/career/workplace/analysis/<topic>.md`.
   - New strategy or plan (negotiation, disclosure, conversation plan): `data/career/workplace/strategy/<plan-name>.md`.
3. Update `career-context.md` in place to reflect the development. Bump `Last updated`.
4. Reassess whether any prior Active Recommendations are now obsolete; remove or revise them.

## Rules

- Do not write event-by-event files to `reports/`. `reports/` is for periodic strategic reviews only (quarterly review, opportunity analysis). Event analyses go to `data/career/workplace/` and are reflected in the context file.
- Do not duplicate detail across the context file and a workplace/ file. The context file summarizes and links; the workplace/ file holds the detail.
- Do not write a new `data/career/research/` file unless the update involves external market research. Internal development analyses live in `workplace/`.

## Linking

The context file must link to any new workplace/ analysis file you write. If you write `workplace/actors/<name>.md`, add a one-line reference in the context file's Key Actors section pointing to it.

## When new intel contradicts prior beliefs

If new intel contradicts something in the context file or a workplace/ file:

1. In the context file, replace the prior assertion with the new one and note the date of revision.
2. In the workplace/ file, note what was previously believed, what changed, and why (with dates).
3. Flag in the response that a prior assumption was revised — don't silently overwrite.
