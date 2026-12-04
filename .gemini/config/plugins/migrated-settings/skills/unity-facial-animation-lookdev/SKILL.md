---
name: unity-facial-animation-lookdev
description: Capture facial animation validation poses in Unity Character LookDev for a specific FacialExpOpt Review Library batch after head prefab generation. Use on its own with a completed prefab receipt, or continue review-batch-to-unity-prefabs from export through pose capture.
---

# Unity facial animation LookDev

Accept the Review Library batch ID or a uniquely matching index. Accept a completed prefab-generation receipt when available. For standalone capture, find the receipt for the selected batch or ask for it if provenance is ambiguous. For export plus capture, run [review-batch-to-unity-prefabs](../review-batch-to-unity-prefabs/SKILL.md) first and pass its receipt directly into this workflow. Reuse the completed export when the user requested capture only.

## Resolve and verify the batch

- Read the live Review Library configuration using the [Review Library workflow reference](../review-batch-to-unity-prefabs/references/workflow-details.md). Resolve the full batch ID and configured Unity project. Never substitute the latest batch or a collection selected in the Unity window.
- Match the receipt's batch, Unity project, and selected attempts to the Review Library. Verify the collection's project-relative asset path, GUID, SHA-256, and ordered completed head IDs. The collection must contain the generated prefabs for those heads. Keep omitted, failed, or disapproved heads explicit. If generation was partial, report partial batch coverage and capture the verified completed subset when the receipt and collection agree.
- Read and use [unity-mcp-orchestrator](../unity-mcp-orchestrator/SKILL.md). Connect to the matching Unity project. Open it with the project's configured editor version if needed. Use an idle editor in Edit Mode and preserve unsaved scenes.
- Use the existing absolute directory configured in `LookDevCapturePreset_FacialAnimValidation.asset` under `OutputFolder`. Unity creates a timestamped `LookDevCapture_…` subfolder there for each run and saves the report, images, and manifest in it.

## Start Unity capture

Run [start_capture.cs.txt](scripts/start_capture.cs.txt) as a C# method body with Unity MCP `execute_code`. Substitute `__PROJECT__` with the normalized absolute project path, `__COLLECTION__` with the Unity asset path, and `__GUID__` and `__HASH__` with the collection identity. Encode each as a C# string literal. Replace `__HEADS__` with comma-separated string literals in the collection's completed head order. Use the verified values from the receipt. Never guess a collection from its filename or modification time.

The launcher opens `Assets/PCRenderAssets/CharacterSharedModules/MHRigLogic/Editor/Scene_MHRigLogic.unity` and opens **Tools > TA Tools > Character LookDev**. It uses the scene directory's `CharLookDevPreset_FacialAnimValidation.asset` and `LookDevCapturePreset_FacialAnimValidation.asset`, verifies the saved Timeline director, and binds the batch to isolated copies of both presets. Applying the capture plan re-applies its linked LookDev preset. Both persistent copies are necessary: changing **收藏集** in the window alone can leave **Capture all batches** pointed at a different collection. Verify the visible collection and the ordered picked prefab list. The launcher calls the same capture runner as **Capture all batches**, with no head limit and the preset's output folder, poses, lighting, camera, and batch-size settings.

Retain the successful MCP result across Unity reloads and add the resolved `batch` and upstream `prefab_receipt` path. Its `output` gives the preset's resolved output root. Find the run beneath it by matching `manifest.json`'s `SourcePreset` to `<folder>/Capture.asset`, using the `folder` returned by the launcher. Save the result as `launch.json` beside that manifest so each run has its own receipt. A timed-out MCP call can still have started capture. Check the preset's output folder, runner state, and editor log before attempting another launch.

## Verify and finish

- Poll that run's `manifest.json` to a terminal state and wait for Unity to return to idle Edit Mode. The runner manages Play Mode and scene snapshots. Preserve unfinished evidence and report the manifest error and absent samples on failure. Keep the preset copies until the runner exits.
- Run `python scripts/verify_capture.py <launch.json> <manifest.json>` using the installed skill path for the script. It verifies the source, ordered prefab list, expected head IDs per image, full capture-group × frame × view coverage, dimensions, verified control/environment checks, image hashes, and generated report hashes. A previous report path in Unity session state is not proof of this run.
- Open the generated HTML report in Codex and inspect representative poses and both views. Check the visual issues requested by the user in the captured poses. Report what was visually reviewed, any poses absent from the preset, and any per-head issues observed. Treat verified capture and facial control playback as evidence of execution, not as acceptance of facial deformation.
- Once Unity is idle and the terminal result is recorded, run [cleanup_capture.cs.txt](scripts/cleanup_capture.cs.txt) through Unity MCP. Substitute the C# string literal `__FOLDER__` with the exact run folder returned by the launcher and verify it belongs to this run. For a pre-launch failure that created copies, recover the folder from the launch/error record. The script rejects active runs and folders with unexpected contents, releases this window's references to the copies, and moves the folder to Unity's trash. Use `safety_checks: false` for this checked cleanup body if Unity MCP blocks `AssetDatabase.MoveAssetToTrash`.
- Report the exact Review batch, captured head count, capture groups, frames, views, verified image count, missing or failed IDs, and links to the report and manifest. Preserve approval decisions. Treat generated captures as local review evidence.
