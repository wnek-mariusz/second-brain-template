# Wiki Page Types

Five page types live under `memory/pages/`. Each has a fixed location and a minimal frontmatter schema.

## 1. Source pages — `memory/pages/sources/<slug>.md`

One per ingested source (article, paper, podcast episode, book, transcript). Captures key takeaways and links out to entities/concepts.

```yaml
---
type: source
title: <full source title>
author: <author or speaker>
published: YYYY-MM-DD
url: <url if applicable>
ingested: YYYY-MM-DD
tags: [topic1, topic2]
---
```

Body sections:

- **Headline** — one paragraph: what is this source, and why did I file it.
- **Key takeaways** — bulleted, in the user's voice. Not bullet-by-bullet summary.
- **Connects to** — list of `[[wiki-links]]` to entity and concept pages this source touched.
- **Quotes** (optional) — short, attributed.

## 2. Entity pages — `memory/pages/entities/<slug>.md`

One per recurring person, organization, place, product, or project.

```yaml
---
type: entity
name: <canonical name>
kind: person | organization | place | product | project
created: YYYY-MM-DD
last_updated: YYYY-MM-DD
sources: [[[sources/foo]], [[sources/bar]]]
---
```

Body sections:

- **Summary** — 1-3 paragraphs in the user's voice. The current state of what the user knows about this entity.
- **Timeline** (optional) — dated events.
- **Connections** — `[[wiki-links]]` to related entities/concepts.
- **Open questions** (optional) — what's still unclear.

When new sources contradict prior claims, leave both with date stamps:

```
### From [[sources/old-article]] (2026-01-12)
Claimed: X.

### From [[sources/new-paper]] (2026-04-08)
Claims: not X, but Y. Contradicts the 2026-01-12 claim.
```

## 3. Concept pages — `memory/pages/concepts/<slug>.md`

One per idea, framework, theory, mental model, or method. Same schema as entity pages, with `type: concept`.

## 4. Synthesis pages — `memory/pages/synthesis/<slug>.md`

One per cross-cutting analysis: comparisons, timelines spanning multiple entities, the user's own emerging thesis on a topic.

```yaml
---
type: synthesis
title: <one-line title>
created: YYYY-MM-DD
last_updated: YYYY-MM-DD
sources: [...]
related: [[[entities/...]], [[concepts/...]]]
---
```

Synthesis pages often come from queries — when a query produces an answer worth keeping, file it here.

## 5. Index — `memory/index.md`

One file, top of the wiki. Catalog of every page, grouped by type, with a one-line summary per page.

```markdown
# Wiki Index

## Sources
- [[sources/foo]] — short summary.
- [[sources/bar]] — short summary.

## Entities
- [[entities/alice]] — one-line description.
...

## Concepts
- [[concepts/two-way-doors]] — Bezos's framework for reversibility.
...

## Synthesis
- [[synthesis/personal-finance-thesis]] — current take, last updated YYYY-MM-DD.
```

Update the index on every ingest, on every synthesis page creation, and during lint.

## Log — `memory/log.md`

Append-only chronological record. Every entry starts with a consistent prefix so `grep "^## \[" memory/log.md | tail -10` works.

```markdown
## [2026-05-15] ingest | The Memex Revisited
- source: [[sources/the-memex-revisited]]
- new pages: [[entities/vannevar-bush]], [[concepts/associative-trails]]
- updated pages: [[concepts/personal-knowledge-management]] (added Bush attribution)
- contradictions: none

## [2026-05-16] query | how does Memex relate to LLM wikis
- relevant pages: [[entities/vannevar-bush]], [[concepts/llm-wiki-pattern]]
- new page: [[synthesis/memex-to-llm-wiki]]

## [2026-05-22] lint
- findings: 2 contradictions, 5 orphans, 3 dangling refs, 1 stale claim
- applied: fixed dangling refs, linked 3 orphans
- deferred: contradictions (waiting on user review)
```
