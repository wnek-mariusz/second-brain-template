# Procedure: lint

Periodically health-check the wiki. Run when the user asks ("lint the wiki", "what's stale in memory?") or proactively suggest after a burst of ingests.

## What to look for

1. **Contradictions across pages.** Two pages claim different things about the same entity/concept. Flag and either reconcile (if the user confirms) or leave both with explicit `## Contradicting claims` sections.
2. **Orphan pages.** Pages with no inbound `[[wiki-links]]` from any other page. Either link them from a relevant hub page, or mark as candidates for deletion.
3. **Dangling references.** `[[wiki-links]]` that point to pages that don't exist. Either create the missing page (if the link target is meaningful) or remove/rephrase the link.
4. **Stale claims.** Claims with old dates that newer sources have likely superseded. Flag for review.
5. **Missing cross-references.** Pages that mention an entity/concept by plain text where a `[[wiki-link]]` would be appropriate.
6. **Index drift.** Entries in `memory/index.md` that point to pages that no longer exist; pages that exist but aren't in the index.
7. **Underdeveloped hubs.** Entity/concept pages that are referenced by many other pages but have very little content of their own.
8. **Coverage gaps.** Major concepts mentioned across many sources but with no dedicated page.

## Steps

1. Read `memory/index.md` and `memory/log.md` (last 20-30 entries).
2. For each lint category above, scan the wiki and collect findings.
3. Produce a lint report inline to the user with:
   - Total counts per category.
   - The top 5-10 most impactful items in each category.
   - Suggested fixes for each.
4. Ask the user which fixes to apply. Do not auto-apply destructive changes (deletions, large rewrites). Auto-apply only cheap, obvious fixes (missing cross-references in clear cases, index/page sync).
5. After applying agreed fixes, append a `lint` entry to `memory/log.md`:
   ```
   ## [YYYY-MM-DD] lint
   - findings: <counts per category>
   - applied: <list>
   - deferred: <list with reasons>
   ```

## Frequency

Suggest a lint pass roughly every 10-20 ingests, or whenever a major synthesis has occurred. Don't lint after every single ingest — too noisy.

## Don'ts

- Don't delete orphan pages without the user's say-so. Some orphans are intentional drafts.
- Don't reconcile contradictions silently. They're often the most interesting thing in the wiki.
- Don't propose a refactor that touches 50 pages just to "tidy up". Lint is health-check, not redesign.
