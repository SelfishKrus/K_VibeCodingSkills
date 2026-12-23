# Edit .codex/AGENTS.md, run this script, then use -Check to verify all outputs.
[CmdletBinding()]
param([switch]$Check)
$ErrorActionPreference = 'Stop'
$source = Join-Path $PSScriptRoot '.codex/AGENTS.md'
$body = [IO.File]::ReadAllText($source).Replace("`r`n", "`n")
if (-not $body.StartsWith("# Global working agreements`n")) { throw "Unexpected rule source: $source" }
$section = [regex]::Match($body, '(?ms)^## Shared defaults\n\n(.+?)\n\n^## ')
$chat = $section.Groups[1].Value
if (-not $section.Success -or $chat.Length -gt 1500) { throw 'Shared defaults must contain 1 to 1500 characters.' }
$targets = [ordered]@{
    'AgentChatInstructions.txt' = $chat
    '.gemini/GEMINI.md' = $body
    '.copilot/instructions/rules.instructions.md' = "---`napplyTo: `"**`"`n---`n`n$body"
}
$pending = foreach ($relative in $targets.Keys) {
    $path = Join-Path $PSScriptRoot $relative
    if ([IO.File]::Exists($path) -and [IO.File]::ReadAllText($path).Replace("`r`n", "`n") -ceq $targets[$relative]) { continue }
    if (-not $Check) {
        if (-not [IO.File]::Exists($path)) { $relative; continue }
        $changes = git -C $PSScriptRoot status --porcelain -- $relative
        if ($LASTEXITCODE -ne 0 -or $changes) { throw "Check and reconcile local edits before syncing $relative" }
    }
    $relative
}
if ($Check -and $pending) { throw "Global rules differ: $($pending -join ', ')" }
foreach ($relative in $pending) {
    [IO.File]::WriteAllText((Join-Path $PSScriptRoot $relative), $targets[$relative], [Text.UTF8Encoding]::new($false))
    Write-Output "Updated $relative"
}
if (-not $pending) { Write-Output 'Local rule bodies and the chat export match their source.' }
