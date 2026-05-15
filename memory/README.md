# memory/

Personal knowledge wiki, owned by the `memory` subagent.

This directory implements Andrej Karpathy's [LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): instead of re-deriving knowledge from raw documents on every query (classic RAG), the LLM incrementally builds and maintains a structured, interlinked wiki that compiles knowledge once and keeps it current.

You curate sources and ask questions. The `memory` agent does all the bookkeeping — summarizing, cross-referencing, filing, flagging contradictions, linting.

## Layout

```
memory/
├── raw/        # Your curated sources (immutable; the agent reads, never writes)
├── pages/      # LLM-maintained wiki pages
│   ├── sources/    # One page per ingested source
│   ├── entities/   # People, organizations, places, products, projects
│   ├── concepts/   # Ideas, frameworks, theories, methods
│   └── synthesis/  # Cross-cutting analyses, comparisons, theses
├── index.md    # Catalog of all wiki pages (the agent's "search engine" at small scale)
└── log.md      # Append-only chronological record of every ingest, query, lint
```

`raw/`, `pages/`, `index.md`, `log.md` are created on first use — they don't have to exist before you start.

## How to use it

1. **Drop a source** into `memory/raw/` — an article, a clipped web page, a PDF, a transcript, a markdown file of your notes.
2. **Ask the router to process it**, e.g. *"ingest the article I just added to memory/raw/"*.
3. The `memory` agent reads it end to end, discusses takeaways with you, writes a source page, updates relevant entity and concept pages, refreshes the index, appends to the log. A single source might touch 10-15 pages.
4. **Query the wiki** later: *"what do I know about X?"*, *"how does Y connect to Z?"*, *"compare the takes on T from my last three reads"*. Answers come from `pages/`. If the wiki has gaps, the agent falls back to raw sources **and fills the gap** before finishing.
5. **Lint periodically**: *"lint the wiki"* — the agent surfaces contradictions, orphans, dangling refs, stale claims.

## Pairing with Obsidian (optional)

The wiki is just markdown with Obsidian-style `[[wiki-links]]`. Open `memory/` as an Obsidian vault and you get backlinks, graph view, and Dataview queries over page frontmatter for free. The LLM writes; you browse.

## Boundaries

- `memory/raw/` is **immutable**. The agent reads only. Treat the raw collection as your source of truth.
- `data/finance/` and `data/career/` are owned by other agents. If a source has cross-cutting implications (a finance book, an article about a target company), the memory agent files the wiki page and notifies the relevant domain agent via `agent-inbox/`.
