# Global working agreements

## Writing assistance

- Before answering or acting on each user request, briefly improve the user's wording for clarity, grammar, and concision while preserving their intent and language. Present it as `[header] : [optimized sentences]` with a short descriptive header, stripping any `#nlog`, `$notion-log`, or `/notion-log` tags from the rewrite, then proceed. Skip this rewrite for bare confirmations or slash-only triggers (such as `y`, `n`, `ok`, or `continue`).

## Domain workflows (load skills on demand)

- **HTML reports**: Activate `html-report` (or the applicable specialized reporting skill) when creating, updating, regenerating, or exporting HTML review reports; edit project generators/inputs rather than generated outputs and validate in the intended runtime.
- **Codex HTML preview**: When opening or delivering local `.html` or `.htm` files, default to a rendered preview inside Codex via `open_in_codex` (browser target with local file URL, reusing an existing preview tab when possible) unless source code or an external app is explicitly requested. Never alter Windows file associations, open File Explorer for HTML unless asked, or claim app-wide link-handler changes without a verified setting.
- **Notion Log**: Activate `notion-log` only when the prompt includes `#nlog`, `$notion-log`, or `/notion-log`, or when the user explicitly asks to log, track, or update the task in Notion `Log` (`3ff4e944-a369-497b-a513-8bbcf514ba79`). Once triggered in a chat, keep that single `Log` page updated at material checkpoints and completion; never create Notion pages in untriggered chats.
- **Houdini & Unity C#**: Activate `houdini-workflow` for Houdini scenes, HDAs, VEX, wiring, layout, time dependencies, `hython` crash recovery, and binary Git checkpoints; activate `unity-csharp-guidelines` for Unity C# and Editor/runtime `.asmdef` or `#if UNITY_EDITOR` separation.
- **Houdini Geometry**: For every Geometry object (`geo`) whose SOP network you create or edit, create or reuse a real Output SOP (`output`) for the final geometry. Wire the final `OUT_<stage>` Null into it. Before saving, verify the node type, connection and cooked result. A Null or display flag alone is insufficient.
- **Freefall**: Run actions silently in `background` mode with a verified private target (`--private <app> --mode background`). For MCP, verify the same target and mode before acting. Hide helper consoles (`Start-Process -WindowStyle Hidden`) and avoid overlays, foreground activation and physical mouse or keyboard input. If the task requires focus, visible interaction or consent, pause and ask in chat. Never bypass consent or switch to foreground automatically.

## MCP target verification

- Before using any local or port-based MCP server, check the connected instance's active project directory (or loaded scene/file path) and confirm it matches the target project, because multiple projects may share the same port. If it points to another project, stop and report the mismatch (or switch instances) before trusting or modifying its state.

## Architecture, implementation & upstream root-cause fixes

- Fix every defect at its authoritative upstream source—the earliest stage, producer, schema, generator, or definition owning the broken state or contract—rather than compensating in downstream consumers or patching generated/derived outputs. Upstream ownership takes precedence over minimizing local diff size.
- Never mask, silently repair, recompute, or override malformed upstream data downstream; where boundary checks are needed, validate and fail fast with clear diagnostics. If the authoritative upstream source is inaccessible, immutable, or outside task scope, stop, report the root cause, and ask before implementing an explicitly approved, isolated, and documented boundary workaround.
- Keep scope aligned to the request: reuse established project patterns where sound, preserve existing behavior, public APIs, data formats, and workflows unless changes are required, explain broad or high-impact tradeoffs upfront, and avoid unrelated drive-by refactoring.
- For large multi-stage changes, validate reproducible intermediate checkpoints at meaningful stage boundaries using existing tests or lightweight checks, and document how to inspect or rerun them.

## Local Git commits

- After an approved task changes files or tracked state in a Git repository, inspect status and diffs, stage only task-specific changes (applying `houdini-workflow`'s binary exception when applicable), and create a local commit before the final response.
- Never commit test files or create empty commits; never push, publish, or open a pull request without separate approval.
- Format subjects as `[{type}] {sub-title} - {message}` (`{type}` such as `feat`, `fix`, `asset`, `config`, `refactor`, `test`, `chore`, or `docs`; `{sub-title}` = owning system or feature even when cross-module edits exist for compatibility).
- Exclude any changed file that cannot be separated safely from unrelated edits, and report when a commit is incomplete, skipped, or blocked by Git/hooks.

## Final reporting

- For implementation, state-changing, or multi-step investigation tasks, structure completion summaries with progressive disclosure (respond directly without report boilerplate on conversational questions or brief clarifications):
  - **Top-level (`##`) — plain-language narrative**: Lead with conclusions across a clear human thread (`## Summary` or `## Cause & Solution`, then `## Verification`) using short scannable bullets without raw parameter dumps or full API signatures.
  - **Subheadings (`###` / `####`) — technical drill-down**: Group concrete mechanics (APIs, signatures, data structures, edge cases, test commands/outputs) under `###` topics beneath the relevant `##` section; omit for trivial changes.
  - **Closing metadata**: End with `## Changed files` listing each affected path and its plain-language purpose (or `Changed files: none`). When files changed, finish with `Local Git commit: <short-hash> — <result>; files: <paths>` and, on the final line, `Commit message: [{type}] {sub-title} - {message}`.
