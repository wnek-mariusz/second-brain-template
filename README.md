# second-brain (template)

Personal AI-powered second brain. Three specialized subagents:

- **finance** — receipts, statements, budgets, transactions, subscriptions, financial reports.
- **career** — career strategy, goal tracking, market research, resume / interview / negotiation prep, workplace dynamics.
- **memory** — personal knowledge wiki built from articles, books, podcasts, papers, journal entries. Implements [Karpathy's "LLM Wiki" pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — the agent ingests sources, writes interlinked markdown pages (entities, concepts, sources, synthesis), maintains an index and log, and lints for contradictions / stale claims.

The top-level `CLAUDE.md` is the **router**: it reads every request and delegates to the right subagent. It never authors content itself.

---

## Quickstart — step by step

### 0. Prerequisites

- [Claude Code](https://docs.claude.com/en/docs/claude-code) installed and authenticated.
- Python 3.x available on `PATH` (only needed if you'll use the PDF bank-statement converter).
- A copy of this directory somewhere on your machine (e.g. `~/Projects/my-second-brain`).

### 1. Open the project in Claude Code

```bash
cd ~/Projects/my-second-brain
claude
```

Claude Code will auto-load:

- `CLAUDE.md` — the router instructions (top of every conversation).
- `.claude/agents/finance.md` and `.claude/agents/career.md` — the two subagents are registered automatically.

### 2. Sanity-check: ask the router what it does

In Claude Code, type:

> What can you do with this project?

You should get a short answer describing the two agents and the router. If the response **answers the question directly without delegating**, the router is misbehaving — re-read `CLAUDE.md` and remind it of the routing rules.

### 3. Customize defaults (optional, ~5 min)

Before your first real query, edit these two spots so the agents match your situation:

- **Default currency** — `.claude/agents/finance.md` says "set your default in `data/finance/finance-context.md`". For now you can also just hard-code it: open `.claude/agents/finance.md`, find the *Conventions* section, replace the example (`USD, EUR, PLN`) with your currency. Or skip this and let the agent ask you on first run.
- **README hint for memory** — `memory/README.md` explains the two patterns (harness-managed vs. in-repo). Decide which you want.

### 4. Bootstrap the **finance** agent

Two equally valid first steps. Pick one:

**(a) You have a bank statement / receipts to ingest.**

```bash
cp ~/Downloads/Account_Statement.pdf inbox/
```

Then in Claude Code:

> Process the bank statement in inbox/

The router routes to `finance`. The agent runs the `ingest` procedure, redacts account/card numbers, writes a CSV to `data/finance/transactions/YYYY-MM-transactions.csv`, and creates `data/finance/finance-context.md` on first run.

**(b) You want to start from a budget you already know.**

> Help me set up my first monthly budget. I earn X per month, rent is Y, etc.

The agent runs the `budget` procedure, writes `data/finance/budgets/current-budget.md`, and bootstraps `finance-context.md`.

After either path, run:

> What's my financial picture right now?

The agent should answer from `finance-context.md` alone. If it has to re-open transaction CSVs, ask it to update the context file so next time the routine question is answered straight from there.

### 5a. Bootstrap the **memory** agent (optional, but the highest-leverage of the three)

The memory agent maintains a personal knowledge wiki. You don't need a special command to start it — just drop a source and ask the router to process it.

```bash
# Save an article you just read (e.g. via Obsidian Web Clipper) as markdown:
cp ~/Downloads/some-article.md memory/raw/
```

Then in Claude Code:

> Ingest the article I just added to memory/raw/.

The router routes to `memory`. The agent reads the source end-to-end, discusses takeaways with you, writes:

- `memory/pages/sources/<slug>.md` — the source page.
- `memory/pages/entities/<name>.md` — for any recurring person/org/place mentioned.
- `memory/pages/concepts/<idea>.md` — for any recurring idea/framework.
- `memory/index.md` and `memory/log.md` — created on first ingest.

Later, when you've ingested 5-10 sources, query the wiki:

> What do I know about [topic] from my recent reading?

The agent answers from the wiki pages, citing them with `[[wiki-links]]`. Open `memory/` as an Obsidian vault for backlinks and graph view.

Every 10-20 ingests, ask the agent to:

> Lint the wiki.

— it'll surface contradictions, orphan pages, dangling references, and stale claims.

### 5b. Bootstrap the **career** agent

> Help me set up my career context. I'm a [role] at [type of company], my main goals for the next 12 months are [...], and I want to track [...].

The agent runs the `strategy-update` procedure and writes `data/career/career-context.md` with sections for Headline, Goals, Recent Developments, Key Actors, Active Recommendations, Signals to Monitor.

Then, when something happens at work:

> [Person] got promoted to [role]; this changes [...].

The agent updates `career-context.md` in place and, if the development warrants it, writes a detail file under `data/career/workplace/` (`actors/<name>.md`, `timeline/<period>.md`, `analysis/<topic>.md`, or `strategy/<plan>.md`).

### 6. Daily-use patterns

| You want to…                                          | What you say to the router                            | What happens                                                          |
| ----------------------------------------------------- | ----------------------------------------------------- | --------------------------------------------------------------------- |
| Process a new receipt or statement                    | drop it in `inbox/`, then "process my inbox"           | `finance` → `ingest` + `categorize`                                   |
| Check budget vs. actual                               | "how am I tracking against budget this month?"        | `finance` → `query` from `finance-context.md`                         |
| Get a weekly or monthly financial summary             | "weekly finance report"                                | `finance` → `report` → writes `reports/YYYY-MM-DD-finance-weekly.md`  |
| Prep for an interview or negotiation                  | "I have an interview at X next Tuesday, help me prep"  | `career` → `prep` → writes a prep doc under `data/career/documents/`  |
| Research a target role or company                     | "research comp for senior PM roles in Berlin"          | `career` → `research` → writes `data/career/research/YYYY-MM-DD-*.md` |
| Capture a new workplace development                   | "[event]; what does this change?"                      | `career` → `strategy-update` → updates context + workplace/ file       |
| Review your resume or LinkedIn                        | "review my resume" (paste it in or point at a file)    | `career` → `review`                                                   |
| Quarterly strategic check-in                          | "quarterly career review"                              | `career` → `analysis` → writes `reports/YYYY-MM-DD-career-quarterly.md` |
| File an article / book / podcast for later            | drop in `memory/raw/`, then "ingest this source"      | `memory` → `ingest` → wiki pages + index + log                        |
| Synthesize what you know across multiple sources      | "what do I know about X?"                              | `memory` → `query` → wiki pages, optionally files a synthesis page    |
| Wiki health-check                                     | "lint the memory wiki"                                 | `memory` → `lint` → report of contradictions/orphans/stale claims     |

### 7. The PDF → CSV converter (optional)

Bank statements often come as PDFs. The repo ships with `tools/pdf-to-csv.py`, originally written for Alior Bank's statement format.

```bash
# Single file
python3 tools/pdf-to-csv.py inbox/Account_Statement.pdf

# All PDFs in a directory, merged
python3 tools/pdf-to-csv.py inbox/ -o data/finance/transactions/ --merge
```

If your bank's statement format differs, you'll need to tweak the parsing regexes in the script. The script auto-redacts account and card numbers before writing.

The slash command `/pdf-to-csv` (defined in `.claude/commands/pdf-to-csv.md`) is also available inside Claude Code.

### 8. Customize as you go

Things that are meant to evolve:

- `agents/finance/reference/categories.md` — add subcategories that fit your spending (`Personal/Childcare`, `Food/Coffee shops`, etc.).
- `data/career/workplace/` — fill `actors/`, `timeline/`, `analysis/`, `strategy/` as workplace dynamics develop.
- `memory/raw/` — your curated source collection grows here. Pair with [Obsidian Web Clipper](https://obsidian.md/clipper) for fast capture.
- `agents/memory/reference/page-types.md` — adjust the page taxonomy if you want different categories (e.g. add `pages/people/` separate from `pages/entities/`).
- `CLAUDE.md` routing table — add rows if you find yourself repeatedly clarifying which agent to use.

### 9. First commit (when you're ready)

The repo is `git init`-ed but has no commits yet. When you're happy with your setup:

```bash
git add .
git commit -m "Initial second-brain setup"
```

Consider pushing to a **private** remote — `.gitignore` excludes obvious sensitive formats, but `data/finance/transactions/*.csv` and `data/career/career-context.md` are not ignored by default and **will** contain personal data once you start using the system.

If you want to keep the financial data fully out of git, add this to `.gitignore`:

```
data/finance/transactions/*.csv
data/finance/budgets/
data/finance/recurring/
data/finance/summary/
data/finance/finance-context.md
```

---

## Directory layout

See `CLAUDE.md` for the full layout. Key entry points:

- `.claude/agents/` — subagent definitions (loaded automatically by Claude Code).
- `agents/<name>/procedures/` — actionable steps per task type.
- `agents/<name>/reference/` — rules, taxonomies, frameworks.
- `data/<domain>/` — structured state the subagent maintains.
- `memory/` — cross-agent persistent memory (initially empty).
- `reports/` — periodic summaries only (weekly / monthly / quarterly).
- `inbox/` — drop raw inputs here for triage.
- `agent-inbox/` — tasks one subagent leaves for another.

## Privacy

`.gitignore` excludes sensitive financial formats and credentials. Never commit raw bank statements, account numbers, or secrets. See step 9 above for tightening the ignore list if you don't want financial data in git at all.

## Troubleshooting

- **Router answers a question itself instead of delegating.** Remind it: "You are a router, not an executor — please delegate to the right subagent." If it keeps drifting, re-read `CLAUDE.md` and check that the routing table covers your phrasing.
- **Agent can't find a context file on first run.** Expected — the agent bootstraps it. If it errors instead, tell it "create the context file from scratch using the procedures in `agents/<name>/procedures/`."
- **PDF converter produces empty CSV.** The parser is tuned to Alior Bank's layout. Open the PDF in a text viewer and check whether the date / amount regexes in `tools/pdf-to-csv.py` match your statement format.
- **Costs feel high.** The router's job is small and cheap, but agents that re-read every CSV on every query are not. If a routine question opens deep files, ask the agent to push the relevant summary into the context file so next time it answers from there alone.
