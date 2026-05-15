# Procedure: query

Answer a question from the wiki. Fall back to raw sources only when the wiki has gaps — and fix the gap before finishing.

## Steps

1. **Read `memory/index.md`** to find relevant pages. The index is your search engine at small/moderate scale.
2. **Open the candidate pages.** Read enough to know whether they answer the question.
3. **Follow cross-references** (`[[wiki-links]]`) when the answer spans multiple pages.
4. **Synthesize the answer** with citations to specific wiki pages: `[[entities/foo]]`, `[[sources/bar]]`. Be specific about which claim came from where.
5. **If the wiki has gaps:**
   - Open the relevant raw sources in `memory/raw/`.
   - Answer the question with citations to raw files.
   - **Before finishing**, update the wiki to fill the gap: write or extend the relevant entity/concept/synthesis page so next time the question can be answered from the wiki alone.
   - Log this in `memory/log.md` as a `gap-fill` entry.
6. **If the answer is itself a valuable new artifact** (a comparison table, a synthesis of three sources, a timeline) — file it back into the wiki as a new page under `memory/pages/synthesis/<topic>.md`, update `index.md`, append to `log.md`. The user's explorations should compound.

## Output forms

The form should match the question:

- Direct factual question → short answer in chat, with wiki-link citations.
- Comparison → markdown table; consider filing under `pages/synthesis/`.
- "What do I know about X?" → reading list of relevant pages, plus a 1-paragraph synthesis.
- "How does X connect to Y?" → mini-essay with wiki links; file under `pages/synthesis/` if novel.
- "Where am I weakest on topic Z?" → list of pages with thin coverage, suggested sources to ingest next.

## Log entry

For routine queries that did not change the wiki, no log entry is needed. For queries that:

- created a new synthesis page,
- filled a gap by extending an existing page,
- exposed a contradiction worth flagging,

append a `query` or `gap-fill` entry to `memory/log.md`:

```
## [YYYY-MM-DD] query | <question summary>
- relevant pages: [[...]], [[...]]
- new page: [[synthesis/<topic>]]
- gap filled: [[entities/<name>]] (added section on X from raw/<file>)
```

## Don'ts

- Don't re-summarize raw sources on every query. That's exactly what the wiki exists to avoid.
- Don't answer from training-data memory if the user is asking about their own sources. Stay grounded in `memory/raw/` and `memory/pages/`.
- Don't leave a gap unfilled if you had to open a raw source to answer. The wiki only stays useful if every query that touched raw sources updates the wiki.
