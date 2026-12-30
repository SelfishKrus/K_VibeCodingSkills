---
name: freefall
description: Run Windows desktop tasks through the installed Freefall agent when the user requests Freefall or Free Fall, including app control, installer wizards, and dry-run previews. For questions about Freefall, explain without initiating desktop actions.
---

# Freefall on Windows

Treat the text following `$freefall` as the requested task. If no task is given, ask what to do. For example, `$freefall open RenderDoc and show its About dialog` means launch RenderDoc if necessary and use Freefall for the dialog.

- **Freefall**: Run actions silently in `background` mode with a verified private target (`--private <app> --mode background`). For MCP, verify the same target and mode before acting. Hide helper consoles (`Start-Process -WindowStyle Hidden`) and avoid overlays, foreground activation and physical mouse or keyboard input. If the task requires focus, visible interaction or consent, pause and ask in chat. Never bypass consent or switch to foreground automatically.

## Prepare the target

- Identify the exact application, process name without .exe, and intended window or project. Inspect process IDs and window titles. Private mode can include multiple windows of the same process. Resolve ambiguity or unrelated sensitive windows before sharing.
- Launch the requested app only if it can start without taking focus or interrupting the user. For installs, verify the package source and integrity, open the interactive wizard, and target its actual process (often `msiexec`). Keep the user’s requested Freefall workflow. Do not silently substitute a silent install.
- Use the native client in the interactive Windows session. The Start menu wrapper defaults to dry-run. Request the appropriate execution permission if sandboxing blocks client configuration or desktop access.

## Run one bounded step

Use PowerShell. Replace the example target and instruction with the verified process and task. Pass instructions as literal argument data, never as executable shell text.

```powershell
$ff = Join-Path $env:LOCALAPPDATA 'Programs\Freefall\bin\freefall-windows.exe'
if (!(Test-Path -LiteralPath $ff -PathType Leaf)) { throw 'Freefall Windows client missing' }
$app = 'qrenderdoc'
$task = 'Open Help, then About RenderDoc. Stop when the dialog appears.'
$mode = 'background'
& $ff --private $app --mode $mode --seconds 3
```

Without `--text` the client checks the connection and sends no screen. Check the output for a verified brain and the named recipients. Keep the existing provider configuration. If sharing would reach an unexpected service, stop before sending frames. Use `dry-run` for previews, which can still share the target window.

```powershell
& $ff --private $app --mode $mode --seconds 120 --text $task
```

If the client requires an interactive consent prompt, pause and ask in chat before showing it. In noninteractive sessions append `--yes` only with authorization for the specific target and recipients verified above. Never use it to approve unrelated actions. Esc twice stops a run while Freefall can receive input. Leave Windows elevation prompts to the user.

## Check the result

- Verify the requested outcome independently through the UI, installed version, log, or resulting file. A client exit code alone is inconclusive. A closing wizard can report `stale_target` or `NoTargetWindow` after success.
- On focus or off-target errors, recheck the target without activating it. Retry only the unfinished step using background controls if the target is verified and focus is unnecessary. Otherwise stop and report the blocker. Keep private mode enabled. Never repeat a potentially completed transaction without checking its state.
- Report what succeeded, what remains, and any blocker. Distinguish a preview from an executed action.
