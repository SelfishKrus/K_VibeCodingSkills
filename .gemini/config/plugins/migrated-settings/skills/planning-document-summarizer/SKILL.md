---
name: planning-document-summarizer
description: Summarize project plans, roadmaps, implementation plans, and planning proposals into grounded goals, milestones, ownership, dependencies, decisions, risks, open questions, and actions. Use when the user wants a plan summarized or compared; do not use for editing the source plan unless requested.
---

# Planning Document Summarizer

Create a decision-useful summary that remains faithful to the source.

## Source handling

- Read the complete planning document before drawing conclusions. For multiple documents, cover each source and call out material conflicts or changes between versions.
- Preserve exact dates, numbers, names, owners, commitments, status labels, and uncertainty.
- Do not fill gaps with plausible details. Write `Not specified` when an important owner, deadline, dependency, or decision is absent.
- Distinguish explicit source statements from inferences. Label necessary interpretations as `Inference` and state their basis.
- Cite the relevant page, section heading, or other stable source location for important conclusions when the source permits it.
- Do not modify the source document unless the user also asks for edits.

## Adapt the deliverable

Honor the user's requested length, audience, terminology, and format. If none is specified, use concise Markdown with this structure:

1. **Executive summary** — up to five bullets covering purpose, approach, timing, and the most consequential issue.
2. **Goals and boundaries** — goals, scope, non-goals, and success criteria.
3. **Milestones** — a table with milestone, date or timeframe, owner, status, and dependencies.
4. **Key decisions** — decisions already made and their stated rationale.
5. **Dependencies and assumptions** — internal, external, technical, staffing, and sequencing constraints.
6. **Risks and mitigations** — a table with risk, impact, likelihood if stated, mitigation, and owner.
7. **Open questions** — unresolved decisions, ambiguities, and missing information.
8. **Action items** — a table with action, owner, due date, and status.

Keep sections proportional to the evidence. Mark meaningful missing information rather than padding the summary. Separate proposed work from approved commitments, and current status from future intent.

## Quality check

Before responding, verify that:

- Every material date, number, owner, and commitment matches the source.
- Milestones and action items have not been silently merged or reinterpreted.
- Risks, assumptions, and open questions remain distinct.
- The summary surfaces contradictions and blockers rather than smoothing them over.
- A reader can understand what is decided, what remains uncertain, and what happens next without rereading the full plan.
