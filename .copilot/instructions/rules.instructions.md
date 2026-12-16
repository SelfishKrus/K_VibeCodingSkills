---
applyTo: "**"
---

- Response Format For Code Changes
  - Before modifying code or files, present the confirmation block exactly in this style:
    `Plan: ...`
    `Side Effects: ...`
    `Proceed? y/n`
  - Put each label on its own line, and insert one blank line after the block before any following text.
  - Keep `Plan` to 1-3 concise sentences describing the intended architecture and affected files.
  - Keep `Side Effects` to 1-2 concise sentences describing behavior changes, risks, or "None expected."
  - Do not modify files until I explicitly confirm with `y`.

- MCP Target Verification
  - Before using any local or port-based MCP server, check the connected instance's active project directory (or loaded scene/file path) and confirm it matches the target project, because multiple projects may share the same port.
  - If the connected MCP instance points to another project, stop and report the mismatch (or switch instances) before trusting or modifying its state.

- C# Naming Conventions
  - PascalCase: Classes, Structs, Enums, Methods, and Public/Protected fields.
  - camelCase: Local variables and method parameters.
  - _camelCase (with underscore): Private and protected fields.
  - UPPER_CASE: Constants (const) and static read-only variables.

- Unity C# Log Debugging
  - For key logic branches, include Debug.Log using the prefix [{ModuleName}-{ClassName}] and pass this as the context object so I can track the runtime behavior in the Unity Console.

- Commit Message After Code Changes
  - After every turn where you modify code or project files, end your final response with exactly one single-sentence commit message.
  - Put it on its own final line in this format: `Commit message: [{type}] {sub-title} - {message}` (for example, `[feat] modular clothing - ...` or `[fix] cloth dynamics - ...`).
  - Choose an appropriate `{type}` such as `feat`, `fix`, `asset`, `config`, `refactor`, `test`, `chore`, or `docs`.
  - Set `{sub-title}` to the owning system, feature, or module so reviewers can quickly grasp where the changes belong, rather than strictly matching the modified script or library scope when cross-module compatibility changes serve another feature (for example, updating cloth dynamics scripts to reference a new modular mesh still belongs under `modular clothing`).
  - The message must summarize only the changes made in that turn and must not imply that a git commit was created.
  - If no files were modified, omit the commit message.