# Procedure: ingest

Process a new source from `memory/raw/` (or pointed at directly by the user) into the wiki.

## Inputs

- A path to a source in `memory/raw/` — markdown article, PDF, transcript, notes, etc. — OR
- A URL the user wants captured (in which case, fetch and save to `memory/raw/` first).
- Optional: user emphasis ("focus on the part about X", "this is for my career track").

## Steps

1. **Read the source end to end.** Do not skim. If it's a PDF, extract text first.
2. **Discuss takeaways with the user briefly** before writing pages. Confirm what's worth filing and what's not — not every source warrants 10 wiki updates.
3. **Read `memory/index.md`** to see what entity and concept pages already exist. Plan which pages this source will touch.
4. **Write a source page** at `memory/pages/sources/<source-slug>.md`:
   - Frontmatter: `type: source`, `created`, `author`, `published`, `url`, `tags`.
   - Body: 1-paragraph headline summary, then key takeaways as a bulleted list, then a "Connects to" section listing entity/concept pages this source links to.
5. **Update or create entity pages.** For each significant person, organization, place, product, or project mentioned:
   - If a page exists in `memory/pages/entities/`, append a new section with a date and a one-line attribution to the source: `### From [[<source-slug>]] (YYYY-MM-DD)`. Add the new claims/details.
   - If no page exists and the entity is significant enough to recur, create one. If it's a one-off mention, just link from the source page and skip creating an entity page.
6. **Update or create concept pages.** Same logic for ideas, frameworks, theories, methods.
7. **Note contradictions explicitly.** If this source contradicts a claim on an existing page:
   - In the existing page, leave both claims with dated attribution. Do not silently overwrite.
   - Flag the contradiction in the wiki link summary on `index.md` if it's structurally important.
   - Mention the contradiction to the user in your response so they can decide which to trust.
8. **Update `memory/index.md`** — add a line for the new source page and any new entity/concept pages. Refresh one-line summaries on pages that materially changed.
9. **Append to `memory/log.md`**:
   ```
   ## [YYYY-MM-DD] ingest | <source title>
   - source: [[sources/<source-slug>]]
   - new pages: [[entities/...]], [[concepts/...]]
   - updated pages: [[entities/...]] (added X), [[concepts/...]] (revised Y)
   - contradictions: <none | brief description with links>
   ```
10. **Cross-domain check.** If the source has financial or career implications, leave a short note in `agent-inbox/YYYY-MM-DD-memory-to-<agent>-<topic>.md` pointing the relevant agent at the new wiki page.

## Rules

- One source can touch 10-15 pages. That's normal. The bookkeeping is the value.
- Do not duplicate raw text in the wiki. The source page summarizes; the raw file holds the original. Link, don't copy.
- Wiki links can be dangling — `[[entities/foo]]` is valid even if `foo.md` does not exist yet. The user might create it later, or you might on the next ingest.
- The summary on each entity/concept page should be in the user's voice over time — keep it tight, attributed, and current. It is not a stack of source dumps.

## Don'ts

- Don't ingest without reading the full source. Skim-summaries miss the connections that make the wiki valuable.
- Don't create entity pages for every name mentioned. Only those that are likely to recur.
- Don't silently overwrite existing claims when a new source contradicts them. Both stay, dated.
- Don't write event-by-event files to `reports/`. Reports belong to domain agents and are periodic.
