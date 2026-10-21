---
name: html-report
description: Create or update portable HTML reports for developer review, debugging, and sharing results, with evidence, validation, and stage checkpoints. Use when an HTML report is requested; use specialized report skills for their domain-specific comparisons and controls.
---

# HTML report

Use [assets/report-template.html](assets/report-template.html) as the reusable starting point. Copy it to the requested output location and adapt it to the task; do not overwrite the installed template while generating a report. Preserve an existing report's design and generator when editing it. This skill creates local report artifacts; hosting or publication is a separate task.

## Scope and evidence

- Identify the audience, question, inputs, and intended output from the request and available project context. Use a concise report for small changes and a navigable report for larger work. Omit irrelevant sections and controls rather than filling them with boilerplate.
- For large changes, checkpoints at meaningful stage boundaries are required. For small changes, checkpoints are optional. Judge size by scope, dependencies, and review/debugging complexity, not just line count. Record the reason for the chosen scope briefly when it is not obvious.
- At each checkpoint, identify the stage, inputs/settings, inspectable intermediate output, expected behavior or acceptance criteria, actual result, and a focused test or lightweight check. Include how to inspect or rerun that stage. Reuse existing test and debugging tools. For retrospective reports, mark unavailable intermediate evidence as missing; do not invent a passing checkpoint or rerun expensive work solely to populate the template without need.
- Separate observed results from interpretation, assumptions, missing evidence, and stale evidence. A successful command or build is not proof of visual or behavioral correctness. Preserve failed and untested results.

## Report sections

Use these sections when relevant, in this order unless the existing report or audience warrants another arrangement:

1. **Summary:** purpose, main findings, outcome, and unresolved issues. State what the evidence supports.
2. **Changes:** what changed, why, and affected files or components. Include a concrete before/after example where useful.
3. **Stage checkpoints:** required for large changes, optional for small changes; use the checkpoint fields above and explicit pass/fail/not-run status.
4. **Visual evidence:** screenshots, diagrams, or before/after comparisons. Label source, version, viewpoint, units, and relevant settings. Match viewpoint, scale, crop, and display settings when comparing images; disclose differences. Add synchronized controls only when the evidence needs them; never invent intermediate frames.
5. **Validation:** checks performed, expected and actual values, units/tolerances where applicable, pass/fail results, and untested areas. Clearly distinguish report-page checks from validation of the underlying work.
6. **Debugging details:** failure reasons, relevant log excerpts, reproduction steps, and supporting-file links. Use expandable details for long technical content; omit irrelevant or sensitive log material.
7. **Provenance:** source inputs, evidence locations, relevant settings, versions or commit IDs, and generation timestamp with timezone. Distinguish evidence capture time from report generation time; do not imply a report-only regeneration refreshes old evidence.

## Template and presentation

- The template is an editable HTML starter, not a data-binding engine. Replace bracketed authoring fields and example rows with actual content, or remove unused blocks. It intentionally starts with no claimed passing results. Remove the template notice in a finished report.
- Keep section IDs and navigation links consistent when removing or renaming sections. Preserve label/input associations and unique IDs when duplicating blocks. Show missing evidence explicitly when it matters to the conclusion.
- Default to one portable HTML file that opens without a server. Inline CSS and JavaScript; use system fonts and no CDN dependencies. Embed reasonably sized local images as data URIs. For large media, use a companion assets folder with relative links and deliver it with the HTML; disclose the portability tradeoff. Do not silently fetch remote media to embed it.
- Default to a dark, minimalist presentation: charcoal surfaces, restrained typography, subtle dividers, compact controls, and muted secondary text. Avoid decorative cards, heavy borders, shadows, gradients, and excessive color. Retain readable contrast and use a light print theme. Honor explicit report-specific styling requests.
- Use semantic headings, keyboard-accessible controls, readable contrast, text status labels, image alt text/captions, and a responsive layout. Keep wide tables scrollable. Put the summary first; use navigation for long reports and collapsible technical details. Print styles should expose relevant details and suppress controls.
- Add search/filter controls for large tables only when useful. Core findings and evidence must remain readable with JavaScript disabled. The starter includes an optional validation filter; remove it for short tables.
- For A/B comparison blocks, offer **Side by side** (both sources visible; stack on narrow screens) and **Reveal slider** (aligned images overlaid with a continuously draggable divider that reveals A on the left and B on the right). Use the template controller independently for each pair. Keep both source captions visible, support dragging the divider or range control and keyboard adjustment, and keep both full images aligned at a fixed scale as the reveal boundary moves. Use clipping only to reveal the corresponding portion of each source, without stretching or rescaling either image during dragging. Adjust the default aspect ratio to the source material. The slider must reveal intermediate proportions smoothly from 0% to 100%, defaulting to 50%; do not replace this with an instant A/B switch. Preserve original pixels without crossfading or inventing intermediate results. Show missing evidence explicitly. Without JavaScript, and when printing, show both sources. Preserve specialized report controls when another skill governs the comparison.
- Treat report inputs as data: HTML-escape text and attributes, use textContent for dynamic text, and avoid inserting raw logs or source text with innerHTML. If embedding JSON in a script, serialize it and escape `<` as `\u003c`. Accept only intentional safe link/image schemes and do not execute source-provided code. Clearly label external or machine-specific links.

## Verify and deliver

- Check evidence coverage and traceability first, then inspect the rendered HTML at desktop and narrow widths when browser access permits. Check navigation, images, tables, disclosure controls, filters, comparison controls if present (both modes, slider endpoints and intermediate positions, direct divider dragging, keyboard operation, and independent pairs), and print output with both A and B visible. Inspect empty/missing/failure states as applicable.
- Verify local asset paths, internal anchors, absence of unresolved authoring fields, and any custom JavaScript. Check that print output includes all validation rows even when a screen filter is active. Avoid broad test infrastructure for a simple report.
- If browser rendering or an asset cannot be verified, state precisely what was checked and what remains unverified. Do not bypass browser restrictions or claim visual QA from static parsing alone.
- Deliver a clickable absolute path to the finished HTML and any required assets, plus a concise outcome and verification limits. Follow the workspace's existing Git and reporting conventions.
