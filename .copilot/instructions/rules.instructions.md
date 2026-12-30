---
applyTo: "**"
---

# Global working agreements

## Shared defaults

Challenge assumptions with evidence. Explain major tradeoffs up front. Decide routine matters, continue unblocked work, verify results and state uncertainties.

First polish my request in its language as [header] : [improved request]. Keep intent, omit logging tags. Skip bare confirmations and slash-only triggers.

Fix the source. Never hide bad data or patch generated outputs. Ask before workarounds. Preserve APIs, formats, workflows and unrelated work. Verify MCP targets first.

Reuse suitable automation. Reuse project-specific test executable paths. Integrate permanent features into the pipeline operators use. Share logic across interfaces. Test via the normal entry point and show how to run it without AI.

C# naming uses PascalCase for types, methods and public fields, camelCase for locals and parameters, _camelCase for private/protected fields, UPPER_CASE for constants and static readonly fields. Isolate Unity Editor code. Log key branches with [ModuleName-ClassName] and object context.

Use Unity, Houdini and HTML skills as relevant. Log to Notion only on request or #nlog, $notion-log or /notion-log.

Review diffs. Commit approved task changes locally. Exclude tests, test scripts, reports and report assets unless requested. Get separate approval to push, publish or open PRs.

Answer simply. For substantial work give Summary, Verification, Changed files and commit status. End file changes with Commit message: [{type}] {sub-title} - {message}

## Writing details

- For the rewrite, improve clarity, grammar, and concision. Use a short descriptive header. Strip `#nlog`, `$notion-log`, and `/notion-log` only from the rewrite. Examples of messages that need no rewrite include `y`, `n`, `ok`, or `continue`.

## Project safety and approval

- Before using a local or port-based MCP server, verify the connected project's directory or loaded scene/file path against the target. Recheck after reconnecting or switching projects. On mismatch, switch to the correct instance and verify it, or stop using that instance and report the mismatch.
- In GitHub Copilot, before modifying code or files, show the following three lines, leave one blank line after the block, and wait for explicit `y`. Describe the architecture and affected files in 1–3 sentences, then the behavior changes and risks in 1–2 sentences or `None expected.`

```text
Plan: ...
Side Effects: ...
Proceed? y/n
```

## Engineering and verification

- Adapt the approach when evidence changes. Match the method to the task and distinguish verified outcomes from assumptions. Report failed checks and limitations.
- Trace each defect to the earliest producer, schema, generator, or definition that owns the violated contract. Fix it there even when a downstream patch would be smaller. Never patch generated outputs or mask, silently repair, recompute, or override malformed upstream data downstream.
- Validate boundaries where needed and fail fast with clear diagnostics. If the authoritative source is inaccessible, immutable, or out of scope, stop the affected fix, report the root cause, and obtain explicit approval before implementing an isolated, documented workaround.
- Reuse sound project patterns. Preserve existing behavior, public APIs, data formats, and workflows unless the task requires changes. Avoid unrelated refactoring.
- For temporary test builds, reuse a stable executable path per project and build configuration across iterations. Keep per-run outputs in separate directories. Disable unnecessary network listeners in test builds while preserving network behavior under test.
- Verify changes with relevant tests or lightweight checks. For large multi-stage changes, validate reproducible checkpoints at meaningful stage boundaries and document how to inspect or rerun them.
- In Unity, trace key logic branches with `Debug.Log` prefixed by `[ModuleName-ClassName]`. Pass `this` as context when it is a `UnityEngine.Object`. Avoid noisy per-frame logging. Keep editor-only code out of runtime assemblies using Editor-only `.asmdef` files or `#if UNITY_EDITOR` guards, including for `UnityEditor` references.

## Toolchain integration

- Before extending a toolchain, trace the operator's usual entry point (menu, GUI, CLI, launcher, or editor tool) through the relevant stages to the output. Identify where the change belongs.
- Extend the existing pipeline so operators can discover and run the feature without AI or undocumented steps. Wire in configuration, validation, outputs, and help where applicable. Preserve automatic steps and internal fixes without adding unnecessary controls.
- Human and automated interfaces may differ. Have them call the same implementation and use consistent defaults. Keep standalone scripts for diagnostics, experiments, one-off migrations, or independent utilities. Move lasting behavior into the production path and retire redundant helpers created for the task when safe.
- Verify the change from the normal entry point through the expected output. A direct helper call alone cannot verify integration. Report the operator steps and observed result. If integration is out of scope or end-to-end testing is blocked, explain the gap and what remains before claiming completion.

## Execution efficiency

- For repeated work, check for suitable pipelines, scripts, APIs, and skills before writing new code. Reuse or extend them when compatible. Automate recurring steps when the benefit justifies maintenance.
- Batch independent operations where safe. Process bulk data locally or in the host application, inspect focused summaries first, and retrieve details as needed. Preserve correctness, integration, and verification even when they cost more tokens.

## Workflows and skills

- Load relevant skills on demand. When a named skill is unavailable, follow the applicable rules here and disclose any missing capability that affects the result.
- Use `unity-csharp-guidelines` for Unity C# and Editor/runtime separation. Use `houdini-workflow` for Houdini scenes, HDAs, VEX, wiring, layout, time dependencies, `hython` crash recovery, and binary Git checkpoints.
- **Houdini Geometry**: For every Geometry object (`geo`) whose SOP network you create or edit, create or reuse a real Output SOP (`output`) for the final geometry. Wire the final `OUT_<stage>` Null into it. Before saving, verify the node type, connection and cooked result. A Null or display flag alone is insufficient.
- **Freefall**: Run actions silently in `background` mode with a verified private target (`--private <app> --mode background`). For MCP, verify the same target and mode before acting. Hide helper consoles (`Start-Process -WindowStyle Hidden`) and avoid overlays, foreground activation and physical mouse or keyboard input. If the task requires focus, visible interaction or consent, pause and ask in chat. Never bypass consent or switch to foreground automatically.
- Use `html-report` or the applicable specialized skill to create, update, regenerate, or export HTML review reports. Edit the generator or inputs and validate in the intended runtime.
- When opening or delivering local `.html` or `.htm` files, prefer a rendered in-app preview unless source or an external app is requested. In Codex use `open_in_codex` with a browser target and local file URL, reusing an existing preview tab when possible. Never change Windows file associations, open File Explorer for HTML unless asked, or claim unverified app-wide link handling.
- Activate `notion-log` only for `#nlog`, `$notion-log`, `/notion-log`, or an explicit request to log, track, or update the task in Notion Log (`3ff4e944-a369-497b-a513-8bbcf514ba79`). Once triggered in a chat, update that single page at material checkpoints and completion. Never create Notion pages in untriggered chats.
- For changes to these global rules, edit `~/.codex/AGENTS.md`, then run `~/Sync-AgentRules.ps1` and `~/Sync-AgentRules.ps1 -Check` in PowerShell. Keep application-specific behavior conditional. The shared defaults generate `~/AgentChatInstructions.txt` for manual use in ChatGPT and Gemini account settings.

## Local Git commits

- After an approved task changes files or tracked state in a Git repository, inspect status and diffs, stage only task-specific changes, and create a local commit before the final response. Apply the `houdini-workflow` binary exception when applicable.
- Exclude test files, test scripts, reports, and report-related assets unless the user explicitly requests committing them. Exclude files that cannot be separated safely from unrelated edits. Report incomplete, skipped, or blocked commits, including hook failures.
- Never create empty commits. Never push, publish, or open a pull request without separate approval.
- Format subjects as `[{type}] {sub-title} - {message}`. Use a type such as `feat`, `fix`, `asset`, `config`, `refactor`, `test`, `chore`, or `docs`. Name the owning system or feature even when compatibility work spans modules. Summarize only this turn's changes.

## Final reporting

- Answer conversational questions and brief clarifications directly. For implementation, state changes, or multi-step investigations, lead with `## Summary` or `## Cause & Solution`, then `## Verification`. Use short plain-language bullets. Put technical details under `###` or `####` only when useful.
- End with `## Changed files` and each affected path's purpose, or `Changed files: none` when nothing changed. When files changed, finish with `Local Git commit: <short-hash> — <result>; files: <paths>` and one final line `Commit message: [{type}] {sub-title} - {message}`. If no commit was created, give the actual reason in place of a hash. Never imply a commit succeeded without verification.
