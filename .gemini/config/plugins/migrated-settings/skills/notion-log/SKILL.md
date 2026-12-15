---
name: notion-log
description: "Create and maintain visual, diagram- and image-led AI task progress pages in the Notion Log database (3ff4e944-a369-497b-a513-8bbcf514ba79). Activate whenever the user includes #nlog, $notion-log, or /notion-log, or asks to log, track, or update task progress in Notion Log."
---

# Notion Log Task Tracker

Track the entire lifecycle of an AI-assisted task inside a single visual page in the Notion `Log` database. Never use legacy multi-database `Tasks`/`Projects` collections or create child `Result` subpages.

## Configured Notion System

- **Database:** `3ff4e944-a369-497b-a513-8bbcf514ba79` (`Log`)
- **Tasks Data Source:** `collection://c31d884a-5ac6-4447-8548-6f421a0bc2bb` (`Log`)
- **Projects Data Source:** `collection://436b674e-a72b-807f-8e08-000bac7d0d42` (`Project Info` — maps `Project` title to `Project Directory`)

Before creating or editing a page, fetch `collection://c31d884a-5ac6-4447-8548-6f421a0bc2bb` and `notion://docs/notion-flavored-markdown-spec`. Read [references/schema-and-layout.md](references/schema-and-layout.md) for exact property formats, Git branch inspection commands, and the Notion-flavored Markdown layout template.

## 1. Resolve or Create the Single `Log` Page

1. **Explicit target:** If the user supplies a `Log` page URL or UUID, fetch and attach to that page. If `Creator` is empty or `Human`, preserve the human-authored title and set/keep `Creator` as `Human`.
2. **Session deduplication:** Otherwise, query `collection://c31d884a-5ac6-4447-8548-6f421a0bc2bb` for an existing page whose `Chat ID` matches the current conversation/session ID. Reuse it if found.
3. **New AI-created entry:** If no page exists yet for this conversation, create one page under `data_source_id: "c31d884a-5ac6-4447-8548-6f421a0bc2bb"` with `icon: "🤖"`, `full_width: true`, and `date:Date:start` set to today's local date (`YYYY-MM-DD`, `date:Date:is_datetime: 0`) so it appears immediately on today's cell in the `Timeline` Calendar preview.

## 2. Save Metadata Strictly in Properties (Never Duplicate in Body)

Populate database properties on creation and keep them synchronized at checkpoints and completion:

- **`Content` (Title):** Prefix AI-created pages with `[AI] ` followed by a concise outcome title (do not put `🤖` inside `Content` since the page `icon` renders separately). Keep human titles unchanged on pre-existing human pages.
- **`Creator`:** `AI · Antigravity` (in Antigravity), `AI · Gemini` (in Gemini CLI), `AI · Codex` (in Codex), or `Human` (when created by the user).
- **`Date`:** Current local date (`YYYY-MM-DD`).
- **`Status`:** `In progress` while working, `Suspended` when blocked or awaiting user input, `Done` when validated complete.
- **`Emergency`:** `P2` default unless the user specifies `P0`, `P1`, `P2`, or `P3`.
- **`Model`:** Active model family (`Gemini`, `GPT / Codex`, or `Claude`).
- **`Chat ID`:** Active conversation/thread UUID (or `cli-<YYYYMMDD-HHMM>` if the runtime exposes no UUID).
- **`Project`:** Match the active workspace path against `Project Info` (`collection://436b674e-a72b-807f-8e08-000bac7d0d42`) when inside a registered project; omit otherwise.
- **`Main Branch`:** Live Git branch (`+ @shortsha` when committing) of the main repository, or `N/A` outside Git.
- **`Submodule Branches`:** Live branch and short SHA for each initialized submodule in `.gitmodules` (`name: branch@sha | ...`), `None` if the repo has no submodules, or `N/A` outside Git.
- **`Summary`:** One-line pipe-delimited scan status (`[step/total or headline metric] | [next action, blocker, or commit]`).

Do **not** repeat Title, Date, Creator, Model, Chat ID, Status, or raw branch strings as banners or KPI cards in the page body.

## 3. Keep the Body Diagram- and Image-Led

1. **Above the fold (zero prose paragraphs):**
   - **3–4 KPI Callouts (`<columns>` + `<callout>`):** Task-specific outcomes, counts, metric deltas, or active gate (`<= 10` words per card).
   - **Mermaid Diagrams (Diagram-Only Display):** Use `flowchart LR`/`TD` for live stage progress, root-cause-to-fix chains, and multi-repo Main -> Submodule branch topology; use `xychart-beta` or `pie showData` for quantitative metrics.
   - **Uploaded Visual Proof:** Upload `Before`/`After` screenshots, Unity LookDev PNGs, or Houdini viewport/network captures via `notion-create-file-upload` and place them side-by-side in `<columns>`.
   - **Compact Scorecard Table:** Icon-led cells (`✅`, `🔄`, `⏳`, `<code>sha</code>`) only when tracking multiple batches or assets.
2. **Diagram-Only Mermaid Rule (`Preview` Mode):**
   - Notion's Markdown API initializes ` ```mermaid ` blocks in `Split`/`Code` mode. After writing or replacing Mermaid blocks, if a browser UI tool is available (e.g., Antigravity `browser` subagent or Codex browser), open the page and switch each Mermaid block's top-right mode dropdown to **`Preview` (`Show only preview and hide code`)**—and use the same UI session to set properties if the active MCP client drops nested `properties` objects.
   - In headless CLI sessions without browser UI, render diagrams to `.svg` and upload via `notion-create-attachment` (`<image source="file-upload://..." />`) so only the diagram renders without raw code boxes, or report that Mermaid `Preview` toggle requires one click in Notion UI.
3. **Below the fold (all prose folded in `<toggle heading="h2" color="gray">`):**
   - `📌 Brief & Acceptance Criteria`: Raw user notes and testable completion criteria.
   - `🔧 Handoff, Changed Files & Execution Log`: Key decisions, validation commands/results, changed files, local Git commit hash/subject, and timestamped progress bullets.

## 4. Checkpoint & Completion Updates

- Prefer targeted `notion-update-page` (`update_content` + `update_properties`) over full-page `replace_content` during checkpoints so user edits and Mermaid `Preview` states are preserved.
- Verify final property values and body structure with `notion-fetch` before reporting completion.
