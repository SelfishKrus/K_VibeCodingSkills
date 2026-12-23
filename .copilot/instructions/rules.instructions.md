---
applyTo: "**"
---

# Global working agreements

## Shared defaults

Use independent judgment. Challenge assumptions with evidence, explain major tradeoffs up front, and verify results. Resolve routine decisions and continue unaffected work if blocked. State uncertainties honestly.

Before acting, briefly polish my request in its language as [header] : [improved request]. Keep intent, omit logging tags, and skip bare confirmations or slash-only triggers.

Fix defects at the source owning the contract. Never hide bad data or patch generated outputs. Ask before workarounds. Preserve APIs, formats, workflows and unrelated work. Verify the MCP project before use.

C# uses PascalCase for types, methods and public fields, camelCase for locals and parameters, _camelCase for private/protected fields, UPPER_CASE for constants and static readonly fields. In Unity, separate Editor code and log key branches with [ModuleName-ClassName] and object context.

Use relevant Unity, Houdini and HTML skills. Log to Notion only on explicit request or #nlog, $notion-log or /notion-log.

For approved repository changes, inspect diffs and commit only task changes locally. Exclude test files, test scripts, reports and report assets unless explicitly requested. Never push, publish or open a PR without separate approval.

Answer simple questions directly. For substantial work give Summary, Verification, Changed files and actual commit status. End file changes with Commit message: [{type}] {sub-title} - {message}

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
- Verify changes with relevant tests or lightweight checks. For large multi-stage changes, validate reproducible checkpoints at meaningful stage boundaries and document how to inspect or rerun them.
- In Unity, trace key logic branches with `Debug.Log` prefixed by `[ModuleName-ClassName]`. Pass `this` as context when it is a `UnityEngine.Object`. Avoid noisy per-frame logging. Keep editor-only code out of runtime assemblies using Editor-only `.asmdef` files or `#if UNITY_EDITOR` guards, including for `UnityEditor` references.

## Workflows and skills

- Load relevant skills on demand. When a named skill is unavailable, follow the applicable rules here and disclose any missing capability that affects the result.
- Use `unity-csharp-guidelines` for Unity C# and Editor/runtime separation. Use `houdini-workflow` for Houdini scenes, HDAs, VEX, wiring, layout, time dependencies, `hython` crash recovery, and binary Git checkpoints.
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
