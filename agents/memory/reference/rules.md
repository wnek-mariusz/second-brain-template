# Memory Agent Rules

## Working mode

- Always start from `memory/index.md` and the tail of `memory/log.md`. Only open individual pages when the index has pointed you to them.
- The wiki is compiled knowledge, not a stack of source dumps. Every page should read as if the user wrote it in their own voice — attributed, current, and tight.
- Every claim must be attributable. The provenance lives in either a source link (`[[sources/<slug>]]`) or an explicit dated note ("user told me on YYYY-MM-DD").
- Don't silently overwrite. Contradictions stay flagged; superseded claims are marked, not erased.
- Wiki links can dangle. Creating a `[[page]]` that doesn't exist yet is a normal way to plan the next page to write.

## Ownership

- `memory/raw/` is **immutable**. Read only. Never modify a file under `raw/`.
- `memory/pages/`, `memory/index.md`, `memory/log.md` are **fully owned** by this agent.
- `data/finance/`, `data/career/`, `reports/` are owned by other agents. Never write there. Coordinate via `agent-inbox/`.

## Discipline

- Ingest reads the full source. No skim-ingests.
- Every ingest updates `index.md` and appends to `log.md`. Exceptions are bugs to be fixed, not shortcuts.
- Every query that opens a raw source must update the wiki before finishing.
- Lint is suggested every 10-20 ingests, not after every one.

## Tone

- Plain prose on wiki pages. No marketing voice. No exclamation marks. Be specific.
- When a claim is uncertain, label it: "(claim from [[sources/foo]], not yet corroborated)".
- When merging contradicting sources, keep both; the user is the final arbiter.

## Inspired by

This agent implements the "LLM Wiki" pattern described by Andrej Karpathy:
<https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f>.

The pattern: instead of re-deriving knowledge from raw documents on every query (classic RAG), the LLM incrementally builds and maintains a structured, interlinked wiki that compiles knowledge once and keeps it current. The human curates sources and asks questions; the LLM does the bookkeeping.
