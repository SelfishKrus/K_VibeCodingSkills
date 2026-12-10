---
name: commit-message
description: Generate a concise subject and per-file commit body from git diff for selected files, then ask before staging or committing locally. Use when the user asks for a commit message, selected-file commit, quick commit prompt, local-only git commit, or invokes $commit-message.
---

# Commit Message

Generate an integrated commit subject plus a compact per-module/file body from selected-file changes, then ask before making a local commit.

## Workflow

1. Determine the selected files from the user prompt.
   - If no files are specified, ask which files to include.
   - Never include unrelated modified files.
   - If a specified file does not exist or is not tracked/modified, report it and ask how to proceed.

2. Include Unity `.meta` companions when applicable.
   - If the selected files are inside a Unity project, check for accompanying `.meta` files before inspecting diffs.
   - Treat a path as inside a Unity project when it is under a directory containing Unity project markers such as `Assets/`, `Packages/manifest.json`, or `ProjectSettings/ProjectVersion.txt`.
   - For every selected file or directory under `Assets/`, `Packages/`, or `ProjectSettings/`, include its exact companion `<path>.meta` when that `.meta` file exists, is tracked, or is modified/untracked in git.
   - For selected directories, also include existing `.meta` files for changed files and changed subdirectories within that selected directory.
   - Show any auto-included `.meta` files under `Selected files:` and use the expanded selected-file list for all later `git status`, `git diff`, `git add`, and `git commit` commands.
   - Do not include unrelated `.meta` files whose asset or directory is outside the selected list.

3. Inspect only the selected files.
   - Run `git status --short -- <files>`.
   - Run `git diff -- <files>`.
   - Run `git diff --cached -- <files>` when staged changes may exist.
   - If both staged and unstaged changes exist for the same selected file, explain that `git add` will include the full selected-file working-tree content, then ask before proceeding.

4. Check for risks before proposing a commit.
   - Warn about secrets, credentials, generated junk, accidental binary changes, or unrelated edits.
   - Stop and ask the user how to proceed if any risk is found.

5. Summarize the selected changes in 1-3 bullets.

6. Generate one commit message with a subject and body.

   Subject:
   - Format: `[{type}] {sub-title} - {message}` (for example, `[feat] modular clothing - ...` or `[fix] cloth dynamics - ...`).
   - Keep under 72 characters when possible.
   - Capture the shared purpose of the selected changes.
   - Choose `{type}` (such as `feat`, `fix`, `asset`, `config`, `refactor`, `test`, `chore`, or `docs`) from the primary intent, not from file count.
   - Set `{sub-title}` to the owning system, feature, or module so reviewers can quickly grasp where the changes belong. Do not bind `{sub-title}` strictly to the modified script or library scope when cross-module edits exist for compatibility (for example, updating cloth dynamics scripts to reference a new modular mesh still belongs under `modular clothing`).
   - In `{message}`, prefer specific verbs such as `Persist`, `Generate`, `Overwrite`, `Remove`, `Validate`, `Compact`, `Save`, or `Refine`.
   - Avoid vague verbs such as `Update`, `Change`, `Improve`, or `Adjust` unless no clearer verb fits.

   Body:
   - Add 1 bullet per selected module/file when multiple modules/files changed.
   - Format each bullet as `- <ModuleNameOrFileName>: <what changed and why/result>.`
   - Keep bullets compact and behavior-focused.
   - Include implementation detail only when it explains user-visible or workflow behavior.
   - If changes span multiple independent intentions, warn that separate commits may be better before proposing the message.

7. Ask exactly:

   `Commit these selected changes locally with this message? y/n`

8. Only if the user explicitly answers `y`:
   - Run `git add -- <files>`.
   - Run `git commit -m "[{type}] {sub-title} - {message}" -m "<body bullets>"`.
   - Run `git rev-parse --short HEAD`.
   - Report the local commit hash and say that nothing was pushed.

9. If the user answers anything other than `y`, do not stage or commit.

## Safety Rules

- Commit only to the current local branch.
- Never run `git push`, `git push --force`, `gh pr create`, or any remote publishing command.
- If the user asks to push, stop and say this skill is local-commit only.
- Never commit without explicit `y` after showing the proposed message.
- Never stage files outside the selected list.
- Never run destructive git commands such as `git reset`, `git checkout --`, or branch deletion.
- Do not amend, squash, rebase, or rewrite history unless the user explicitly asks outside this skill.
- If a command fails, report the failure and stop; do not try a different commit command silently.

## Output Shape

Before confirmation, respond with:

```text
Selected files:
- <file>

Summary:
- <change>

Commit message:
[{type}] {sub-title} - {message}

- <ModuleNameOrFileName>: <what changed and why/result>.
- <ModuleNameOrFileName>: <what changed and why/result>.

Commit these selected changes locally with this message? y/n
```

After a successful commit, respond with:

```text
Created local commit <hash>.
Nothing was pushed.
```
