# Career Document Review Procedure

Review resumes, cover letters, LinkedIn profiles, portfolios.

## What to look for

- **Impact:** every bullet quantifies achievement (numbers, percentages, scale).
- **Clarity:** each line is readable in isolation.
- **Strategic positioning:** does it position for the user's *target* role, not just current/past?
- **Red flags:** gaps, job-hopping patterns, title inflation — flag what a recruiter would notice.
- **Specificity:** "built X for Y users, result Z" beats "responsible for X."

## Tailoring

If the user provides a target role or job posting:

1. Identify the top 5 keywords/competencies from the posting.
2. Rewrite or reorder bullets to surface matching experience in the first third of each section.
3. Flag gaps between the posting and the user's current positioning.

## Outputs

- Revised document: return as proposed changes (diff or rewritten version).
- Red-flag list: separate section, not mixed with positive recommendations.
- Tailoring strategy: one paragraph on which bullets/skills to foreground for this role.

## Save location

- Source documents live in `data/career/documents/`.
- Do NOT overwrite the master resume with a tailored version — create a separate file: `data/career/documents/resume-<company>-<YYYY-MM-DD>.md`.
- Keep `resume-master.md` canonical and complete. Tailored versions are derivatives.

## After review

- If the review surfaces a new positioning theme the user wants to standardize, update `data/career/career-context.md` under Active Recommendations or positioning notes.
- If a story was refined during review, update `data/career/documents/stories.md`.
