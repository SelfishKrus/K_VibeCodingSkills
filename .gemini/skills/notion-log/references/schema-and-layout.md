# Notion `Log` Schema, Git Inspection & Visual Layout Reference

## 1. Data Source Schema (`collection://c31d884a-5ac6-4447-8548-6f421a0bc2bb`)

| Property | Type | Valid Values / Format |
| --- | --- | --- |
| `Content` | `title` | `[AI] <Actionable title>` for AI-created; keep original for Human |
| `Creator` | `select` | `Human`, `AI · Antigravity`, `AI · Gemini`, `AI · Codex`, `AI · Claude` |
| `Status` | `status` | `Not started`, `In progress`, `Suspended`, `Done` |
| `Emergency` | `select` | `P0`, `P1`, `P2`, `P3` |
| `Model` | `select` | `Gemini`, `GPT / Codex`, `Claude` |
| `Chat ID` | `text` | Conversation/Thread UUID (or `cli-YYYYMMDD-HHMM`) |
| `Project` | `relation` | Array of page URLs from `collection://436b674e-a72b-807f-8e08-000bac7d0d42` |
| `Main Branch` | `text` | `<branch>` (append `@<short-sha>` on commit) or `N/A` |
| `Submodule Branches` | `text` | `<name>: <branch>@<short-sha> \| ...`, `None`, or `N/A` |
| `Summary` | `text` | `<step or metric> \| <next step, blocker, or commit>` |
| `Starred` | `checkbox` | `"__YES__"` or `"__NO__"` |
| `date:Date:start` | `date` | `YYYY-MM-DD` (set `date:Date:is_datetime: 0`) |

## 2. Inspect Main & Submodule Git Branches (PowerShell)

```powershell
$root = "<repo-root>"
$mainBranch = git -C $root branch --show-current
if (-not $mainBranch) { $mainBranch = "detached@" + (git -C $root rev-parse --short HEAD) }
$mainSha = git -C $root rev-parse --short HEAD
Write-Output "Main Branch: $mainBranch@$mainSha"

$gitmodules = Join-Path $root ".gitmodules"
if (Test-Path $gitmodules) {
  $paths = git config --file $gitmodules --get-regexp path | ForEach-Object { ($_ -split '\s+', 2)[1] }
  $subs = foreach ($rel in $paths) {
    $sub = Join-Path $root $rel
    $name = Split-Path $rel -Leaf
    if (Test-Path (Join-Path $sub ".git")) {
      $b = git -C $sub branch --show-current
      if (-not $b) { $b = "detached@" + (git -C $sub rev-parse --short HEAD) }
      $sha = git -C $sub rev-parse --short HEAD
      "$name: $b@$sha"
    } else {
      "$name: uninitialized"
    }
  }
  Write-Output ("Submodule Branches: " + ($subs -join " | "))
} else {
  Write-Output "Submodule Branches: None"
}
```

## 3. Visual-First Notion-Flavored Markdown Template

Do **not** include property banners (`Title`, `Date`, `Creator`, `Chat ID`, `Model`) in the body. Use `Preview` mode (diagram-only) for every Mermaid block:

````markdown
<columns>
<column ratio="33">
<callout icon="🎯" color="blue_bg">
<b>Scope / Target</b>

<b>[Count or Target]</b>

[Short context]
</callout>
</column>
<column ratio="33">
<callout icon="📈" color="green_bg">
<b>Headline Result</b>

<b>[Delta or Pass Rate]</b>

[Short evidence]
</callout>
</column>
<column ratio="34">
<callout icon="⏭️" color="orange_bg">
<b>Next Gate</b>

<b>[Current Gate]</b>

[Action or Done]
</callout>
</column>
</columns>

## 🗺️ Task Progress

```mermaid
flowchart LR
  S1["1. Diagnose ✅"]:::done --> S2["2. Implement & Validate 🔄"]:::active --> S3["3. Commit & Verify ⏳"]:::wait
  classDef done fill:#c8e6c9,stroke:#2e7d32,color:#000
  classDef active fill:#bbdefb,stroke:#1565c0,color:#000
  classDef wait fill:#eeeeee,stroke:#9e9e9e,color:#000
```

## 🖼️ Visual Evidence & Topology

<columns>
<column ratio="50">
<!-- Upload Before screenshot or root-cause diagram -->
</column>
<column ratio="50">
<!-- Upload After screenshot or Main -> Submodule Mermaid topology -->
</column>
</columns>

---

<toggle heading="h2" color="gray">
📌 Brief & Acceptance Criteria

- [Raw user request & acceptance criteria]
</toggle>

<toggle heading="h2" color="gray">
🔧 Handoff, Changed Files & Execution Log

- **Changed Files:** `[path]` — [purpose]
- **Validation:** `[command]` — [outcome]
- **Commit:** `<short-hash>` — `[type] sub-title - message`
- **Execution Log:**
  - `YYYY-MM-DD HH:MM +08:00` — [Milestone note]
</toggle>
````

## 4. Antigravity Execution-Tier Workaround

If `call_mcp_tool` on an execution-tier model drops nested JSON objects (`pages` or `properties` serialized as `null`):
1. Duplicate an existing blank/template row with `notion-duplicate-page` (flat `page_id` string) or use `notion-update-page` (`command: "replace_content"`, `icon: "🤖"`).
2. Use the `browser` subagent on `https://app.notion.com/p/<page_id>` to fill in the page title & properties and switch all Mermaid blocks to `Preview`.
