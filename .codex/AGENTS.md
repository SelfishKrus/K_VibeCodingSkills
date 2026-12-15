# Global working agreements

## Writing assistance

- Before answering or acting on each user request, first briefly improve the user's wording for clarity, grammar, and concision while preserving their intent and language. Present it as `[header] : [optimized sentences]`, using a short, descriptive header, then proceed with the requested task.

## HTML report workflow

- When creating, updating, regenerating, or exporting an HTML review report, read the applicable reporting skill (`html-report` or a relevant specialized skill) and discover the project's existing report generator first.
- Reuse the project's input definitions, templates, rendering code, and validation. Make persistent changes in those sources, then regenerate the output. Preserve approved presentation, evidence, storage, and export conventions unless the requested change requires otherwise.
- Validate required data, referenced assets, and applicable interactions through the report's intended runtime. Follow the HTML preview defaults below when delivering the result, and state any verification that could not be completed.

## HTML preview defaults

- When delivering or opening local `.html` or `.htm` files, default to a rendered preview inside the Codex window, unless the user explicitly requests source code or an external application.
- Prefer `open_in_codex` with a browser target and the local file URL to show the HTML result. A source-file link alone does not satisfy the preview preference. Keep the existing preview tab when possible.
- Apply this preference across projects and future chats. Do not change Windows file associations or open File Explorer for HTML unless explicitly requested.
- Distinguish this agent delivery preference from the app's global link-click behavior. Do not claim that the app's default HTML link handler was changed without a supported setting and verification.

## Notion Log task tracking

- Activate the `notion-log` skill whenever a prompt includes `#nlog`, `$notion-log`, or `/notion-log`, or when the user asks to track, log, or update the task in Notion `Log` (`3ff4e944-a369-497b-a513-8bbcf514ba79`). Strip `#nlog`, `$notion-log`, or `/notion-log` when presenting the `Writing assistance` rewrite.
- Keep each tracked task in a single `Log` page (`collection://c31d884a-5ac6-4447-8548-6f421a0bc2bb`) dated to the current local day for Calendar preview; never use legacy multi-database `Tasks`/`Projects` pages or child `Result` subpages.
- Save metadata strictly in Notion Properties (`Content` prefixed with `[AI] ` for AI-created pages, `Creator` set to `AI · Antigravity`, `AI · Gemini`, `AI · Codex`, or `Human`, `Date`, `Status`, `Emergency`, `Model`, `Chat ID`, `Project`, `Main Branch`, `Submodule Branches`, and `Summary`) without repeating those fields in the page body.
- Keep the page body diagram- and image-led above the fold (with Mermaid blocks displayed as diagram-only `Preview` or uploaded SVG/images) and fold prose details into collapsed toggles. Once triggered in a conversation, update the same `Log` page at material checkpoints and task completion (`Done` or `Suspended`); do not create Notion pages in untriggered chats.

## Implementation

- Make the smallest safe, localized change that fully satisfies the request. Preserve existing behavior, architecture, public APIs, data formats, workflows, and visual design unless the request requires otherwise.
- Reuse existing patterns before adding abstractions, dependencies, files, or configuration. Avoid unrelated refactoring, cleanup, renaming, formatting, optimization, and speculative extensibility.
- Inspect the affected behavior and nearby conventions before editing. Review the task diff and run focused validation afterward. Explain broad or high-impact tradeoffs before proceeding.
- For large changes, establish checkpoints at meaningful stage boundaries; checkpoints are optional for small changes. At each checkpoint, make the intermediate output easy to inspect and reproduce, define its expected behavior or acceptance criteria, and validate it with focused unit tests where appropriate or lightweight checks otherwise, so developers can review results and isolate failures. Reuse existing testing and debugging tools, and document how to inspect or rerun each checkpoint.

## Root-cause and upstream fixes

- Trace every defect to its authoritative source—the earliest stage, producer, or definition that owns the broken data, state, or contract—and fix it there rather than compensating in downstream consumers. Upstream ownership takes precedence over minimizing local diff size or staying within the layer where the symptom appears.
- Do not mask, silently repair, recompute, or override malformed upstream outputs in downstream stages, initialization paths, or consumers. Where boundary checks are needed, validate and fail fast with clear diagnostics instead of silently patching invalid inputs.
- Never patch generated outputs, derived artifacts, or consumer layers to work around defects in their upstream sources, generators, schemas, or configurations; fix the source and regenerate or rebuild.
- If the authoritative upstream source is inaccessible, immutable (such as a third-party dependency), or outside the current tool or task scope, stop, report the upstream root cause, and ask before proceeding rather than inventing a downstream workaround. Implement a downstream workaround only with explicit approval, isolate it at the earliest possible boundary, emit a clear diagnostic, and document why the upstream fix is blocked and when the workaround can be removed.

## Houdini session recovery

- If the active Houdini session crashes and its MCP port is unreachable, continue the work with `hython`.

## Houdini wiring

- Prefer direct wires within SOP networks and explicit inputs/outputs between subnets or HDAs. Use layout and reroute dots to keep wires readable.
- Use Object Merge only for external imports or documented cases where wiring is impractical. Place imports at module entries, name them IN_<source>, and reference stable OUT_<stage> nodes.
- Reuse imported streams through wires; avoid duplicate imports and hidden geometry references when wired inputs are available.
- Preserve and verify geometry, transforms, attributes, groups, packing, and time dependencies when rewiring.
- Keep the main geometry flow traceable through visible wires.

## Houdini node layout

- Lay out affected nodes compactly in dependency/cook order from top to bottom, with sources above consumers and final outputs at the bottom. Derive placement from actual connections; keep intentional feedback loops distinct and labeled.
- Use the smallest spacing that keeps node names, displayed comments, ports, and wires readable at a practical working zoom. Account for visible text and annotation bounds, not just node bodies. Increase spacing locally where needed rather than spreading out the entire network.
- Align sequential chains vertically and keep parallel branches in nearby columns, converging close to their consuming node. Keep logical stages tightly grouped, with only modest extra gaps between stages. Avoid excessive column widths, long empty wire runs, and oversized network boxes.
- Keep network boxes in the same Houdini network visually separate, with a small gap between their outer bounds. Recheck box boundaries after the final layout and resizing.
- Keep names and comments unobstructed by nodes, wires, box titles, or sticky notes. Place annotations close to the nodes they explain with enough clearance to read them. Minimize wire crossings and use reroute dots where they improve clarity without adding unnecessary space.
- Finish layout after all nodes and connections are in place, including inside affected subnets. Treat automatic layout as a starting point and tighten excessive spacing. Preserve unrelated user layouts and do not change wiring, parameters, or behavior solely to improve appearance.
- Before saving and reporting completion, visually inspect each affected network at a readable working zoom and as an overview. Correct overlaps, obscured names or comments, unnecessary empty space, and dependency-order violations. If visual inspection is unavailable, check positions and connections programmatically and report that text readability remains unverified.

## Houdini time dependencies

- Prevent timeline scrubbing from unnecessarily recooking or rebaking branches whose outputs should be time-independent. Remove unintended time dependencies and, where appropriate, use a Time Shift with an explicit constant frame or a validated cache to isolate static work before expensive processing. Preserve intentional animation and simulation dependencies. Verify by scrubbing across frames that static work is not repeated and time-dependent outputs still update correctly; report when this cannot be verified.

## Unity Editor scripts

- Place Unity Editor scripts under an Editor-only assembly definition (`.asmdef` with `includePlatforms` limited to `Editor`) so they are excluded from shipped packages and runtime builds; otherwise, wrap all Editor-specific code and `UnityEditor` references in `#if UNITY_EDITOR` ... `#endif`.

## Local Git commits

- After an approved task changes files or software state in a Git repository, inspect status and diffs, stage only task-specific files or separable hunks, and create a local commit before the final response.
- Do not commit test files to Git.
- Use a concise subject in the form `[{type}] {sub-title} - {message}` (for example, `[feat] modular clothing - ...` or `[fix] cloth dynamics - ...`), with an appropriate `{type}` such as `feat`, `fix`, `asset`, `config`, `refactor`, `test`, `chore` or `docs`. Set `{sub-title}` to the owning system, feature, or module so reviewers can quickly grasp where the changes belong; it is not strictly bound to the modified script or library scope when cross-module compatibility changes serve another feature (for example, updating cloth dynamics scripts to reference a new modular mesh still uses the `modular clothing` subtitle). Never push, publish, or open a pull request without separate approval.
- If a changed file cannot be separated safely from unrelated or user-authored edits, exclude it and report the commit as incomplete or skipped. Apply the `houdini-workflow` skill's binary exception when it governs the task.
- Do not create empty commits. Report when no task-specific changes exist or Git or hooks prevent the commit.

## Final reporting

- Structure every task-completion summary using progressive disclosure so the main takeaway is clear in seconds and technical depth is optional:
  - **Top-level sections (`##`) — plain-language narrative**: Follow a human reasoning thread (`## Summary` or `## Cause & Solution`, then `## Verification`). Explain what was wrong or needed, why it happened, how the approach solves it, and the verified outcome in plain language. Keep raw data, parameter dumps, and full API signatures out of this layer; mention at most the owning module or concept name.
  - **Deeper subheadings (`###` / `####`) — technical drill-down**: Place concrete implementation mechanics—API interfaces, function signatures, data structures, edge cases, and test commands/outputs—under topic-specific `###` subheadings beneath the relevant `##` section so readers only dig in when interested. Omit `###` layers for trivial changes where no deep technical detail exists.
  - **Scannable formatting**: Use descriptive headings and short bullet points rather than dense paragraphs. Lead each section or bullet with the conclusion before the supporting detail.
- End every completed task with a `## Changed files` section listing each added, modified, renamed, or deleted path and its plain-language purpose. Write `Changed files: none` when applicable.
- When files changed, finish with `Local Git commit: <short-hash> — <result>; files: <paths>` and, on the final line, `Commit message: [{type}] {sub-title} - {message}`.
