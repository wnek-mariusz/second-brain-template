# Procedure: update

Use when new information (from conversation, a small source not worth a full ingest, or a correction from the user) needs to be merged into an existing wiki page.

## When to use `update` vs `ingest`

- `ingest`: the user dropped a new source into `memory/raw/`. Full procedure, touches many pages.
- `update`: a small change — the user told you a fact directly, corrected something, or extended a single page. No new source file, no multi-page sweep.

If you're unsure, default to `update` for changes touching ≤2 pages, `ingest` for anything bigger.

## Steps

1. Read `memory/index.md` to confirm the target page exists. If it doesn't, create it under the right category.
2. Open the page. Decide whether the new information:
   - **Extends** existing claims → append a new dated section.
   - **Contradicts** an existing claim → leave both, dated. Note the contradiction.
   - **Supersedes** a stale claim → mark the old claim with strikethrough and a `superseded YYYY-MM-DD by ...` note. Don't delete the original; the history matters.
3. Update the page's `last_updated` frontmatter field.
4. If the update changes the page's one-line summary materially, update it in `memory/index.md`.
5. Append a log entry to `memory/log.md`:
   ```
   ## [YYYY-MM-DD] update | <page name>
   - page: [[<category>/<page>]]
   - change: <one-line description>
   - source: <user (conversation) | raw/<file> | other>
   ```

## Provenance

Every claim on a wiki page should be attributable to a source. When the source is "the user said so in conversation on YYYY-MM-DD", write that. Don't let unsourced claims accumulate — they corrode the wiki's trust over time.

## Don'ts

- Don't silently rewrite history. If a claim turns out to be wrong, mark it as superseded, don't pretend it was never there.
- Don't create a new page just because one detail doesn't fit on an existing one. Try to find the right home first.
- Don't update `memory/raw/`. Ever. Raw is immutable.
