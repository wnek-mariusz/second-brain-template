# Procedure: prep

Use for interview, compensation negotiation, or strategic-conversation prep.

## Inputs

- The user's stated goal (role, target comp, key concession, etc.)
- The target audience (interviewer, manager, recruiter, skip-level)
- Any constraints (time, format, BATNA, prior commitments)

## Steps

1. Read `data/career/career-context.md` for the user's current position and recent developments.
2. Read `agents/career/reference/frameworks.md` and pull the framework that applies (BATNA, leverage moments, attribution-before-amplification, etc.).
3. Open the relevant detail file if one exists:
   - For interview prep: relevant entries in `data/career/documents/stories.md` (STAR stories) and `data/career/documents/resume-master.md`.
   - For internal negotiation: prior conversation notes in `data/career/workplace/timeline/`.
   - For external offer negotiation: market comp data in `data/career/research/`.
4. Identify the **specific** thing this prep needs that the user does not already have. Generic talking points are not the deliverable.

## Output

- For interview prep: `data/career/documents/interview-prep-<role>-<company>.md` covering tailored intro, top 3 stories mapped to likely questions, comp anchor, questions to ask.
- For negotiation: `data/career/workplace/strategy/<negotiation-name>.md` for internal negotiations (e.g., comp adjustment, role change). For external offers: `data/career/research/<YYYY-MM-DD>-offer-<company>.md`.
- For strategic conversation (1:1 with skip-level, exec, mentor): a focused brief, often inline in the response. If durable, write to `data/career/workplace/strategy/<conversation-name>.md`.

## Content of any prep file

1. Write the plan to the right destination covering:
   - Goal — what success looks like specifically.
   - Audience — what they care about, what they're skeptical of.
   - Open with — first 60 seconds of the conversation.
   - Three anchors — the points you must hit. Cut the rest if needed.
   - Anticipated objections — and your response to each.
   - Ask — the explicit ask, with fallback positions.
   - Closing — how you leave the conversation.

2. After the conversation happens, update `career-context.md` with the outcome and any new intel.
3. If the user wants to capture what they learned, write a new workplace/ file (timeline or analysis) — don't edit the prep file retroactively.

## Don'ts

- Don't produce a generic interview-prep doc with "tell me about yourself" templates. The user has access to those.
- Don't recommend negotiating without a BATNA. Strengthen the BATNA first if it's weak.
- Don't write the prep file and forget to update the context file with the outcome afterwards.
