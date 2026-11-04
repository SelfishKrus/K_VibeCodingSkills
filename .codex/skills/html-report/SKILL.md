---
name: html-report
description: Create or update HTML reports with linked media for developer review, debugging, and sharing results, with evidence, validation, and stage checkpoints. Use when an HTML report is requested; use specialized report skills for their domain-specific comparisons and controls.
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
- Generate a lightweight `.html` file with media referenced by path or URL instead of embedded payloads or base64 data URIs. Prefer relative paths to retained local media; use explicit file URLs or remote URLs when needed and label machine-specific or network dependencies. Inline CSS, JavaScript, and small report data as appropriate; use system fonts. The HTML does not need to work when copied alone. Keep referenced local media available for the lifetime of the report.
- Default to a dark, minimalist presentation: charcoal surfaces, restrained typography, subtle dividers, compact controls, and muted secondary text. Avoid decorative cards, heavy borders, shadows, gradients, and excessive color. Retain readable contrast and use a light print theme. Honor explicit report-specific styling requests.
- Use semantic headings, keyboard-accessible controls, readable contrast, text status labels, image alt text/captions, and a responsive layout. Keep wide tables scrollable. Put the summary first; use navigation for long reports and collapsible technical details. Print styles should expose relevant details and suppress controls.
- Add search/filter controls for large tables only when useful. Core findings and evidence must remain readable with JavaScript disabled. The starter includes an optional validation filter; remove it for short tables.
- For A/B comparison blocks, offer **Side by side** (both sources visible; stack on narrow screens) and **Reveal slider** (aligned images overlaid with a continuously draggable divider that reveals A on the left and B on the right). Use the template controller independently for each pair. Keep both source captions visible, support dragging the divider or range control and keyboard adjustment, and keep both full images aligned at a fixed scale as the reveal boundary moves. Use clipping only to reveal the corresponding portion of each source, without stretching or rescaling either image during dragging. Adjust the default aspect ratio to the source material. The slider must reveal intermediate proportions smoothly from 0% to 100%, defaulting to 50%; do not replace this with an instant A/B switch. Preserve original pixels without crossfading or inventing intermediate results. Show missing evidence explicitly. Without JavaScript, and when printing, show both sources. Preserve specialized report controls when another skill governs the comparison.
- Treat report inputs as data: HTML-escape text and attributes, use textContent for dynamic text, and avoid inserting raw logs or source text with innerHTML. If embedding JSON in a script, serialize it and escape `<` as `\u003c`. Accept only intentional safe link/image schemes and do not execute source-provided code. Clearly label external or machine-specific links.

## Report storage, size, and cleanup

- **Predictable location:** Follow the project's existing report location; otherwise use `reports/<task-slug>/report.html`. Regenerate the same report in place. Create timestamped copies only when history is requested or needed for a documented comparison. Display report identity, generation time with timezone, and source revision when available inside the HTML.
- **Size budget:** Keep media outside the HTML to limit its size for Codex preview. Target 10 MiB or less per HTML file; flag files exceeding 25 MiB. These are review thresholds, not verified Codex size limits. Report the final HTML size and explain unavoidable excess without omitting required evidence.
- **Efficient evidence:** Reference only media used by the report and reuse existing files where practical. For generated derivatives, resize images to the resolution needed for inspection and choose suitable compression. Preserve lossless images and original resolution when pixel-level comparison requires them. Keep relevant log excerpts in the HTML and link complete logs or raw datasets when needed.
- **Disposable intermediates:** Generate temporary screenshots, converted images, and staging files in a dedicated, task-owned temporary directory. After successful verification, remove intermediates created by that run. Never treat source inputs, original captures, or user-authored files as disposable.
- **Safe replacement:** Build and validate a temporary HTML file before replacing an existing report. If generation or validation fails, preserve the previous valid report and report the failure.
- **Explicit cleanup ownership:** Keep a small manifest outside the HTML recording generated paths, purpose, size, whether each artifact is disposable or retained, and a content hash to detect subsequent modifications. The manifest is local bookkeeping, never a dependency of the HTML. Mark generated media referenced by the current report as retained, not disposable. Cleanup must operate only on explicitly owned artifacts within the designated report directory or task-owned temporary directory. Never infer ownership from filenames or age alone. Resolve and check absolute target paths before deletion; skip modified, tracked, unknown, or linked paths that could affect files outside the designated directory.
- **Bounded history:** Keep one current report by default. Retain additional versions only under an explicit retention policy. Cleanup of previously retained reports requires a user request or an already authorized cleanup policy; preview candidate paths and total reclaimable space before deletion.

## Verify and deliver

- Check evidence coverage and traceability first, then inspect the rendered HTML at desktop and narrow widths when browser access permits. Check navigation, images, tables, disclosure controls, filters, comparison controls if present (both modes, slider endpoints and intermediate positions, direct divider dragging, keyboard operation, and independent pairs), and print output with both A and B visible. Inspect empty/missing/failure states as applicable.
- Verify the HTML from its intended location through `file://`, including referenced media and interactive controls. Check that local media paths resolve, required remote URLs load when network access is available, and dependencies are documented. Check for broken internal anchors, unresolved authoring fields, and errors in custom JavaScript. Check that print output includes all validation rows even when a screen filter is active. Avoid broad test infrastructure for a simple report.
- If browser rendering or an asset cannot be verified, state precisely what was checked and what remains unverified. Do not bypass browser restrictions or claim visual QA from static parsing alone.
- Deliver a clickable absolute path to the finished HTML, its file size, referenced media locations, and the cleanup directory and manifest location, plus a concise outcome and verification limits. Follow the workspace's existing Git and reporting conventions.
