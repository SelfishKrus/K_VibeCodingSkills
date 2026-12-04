---
name: review-batch-to-unity-prefabs
description: Export a specified FacialExpOpt review batch into its configured Unity project, initialize FBX state, replace approved head exports, apply import settings, generate corrected meshes and head prefabs, and refresh batch status. Use for the complete review-library-to-Unity workflow, with optional facial pose validation.
---

# Review batch to Unity head prefabs

Require a user-supplied batch identifier. Resolve a short batch index against the Review Library and require a unique match. Ask for the identifier if missing or ambiguous. Freeze the resolved full batch ID for the run. Never substitute the latest batch or All Heads.

Creating or editing this skill authorizes skill files only. Executing it for a named batch authorizes the steps below, including replacing that batch's exported files while retaining Unity references.

Read [workflow-details.md](references/workflow-details.md) before execution. Use the installed [unity-head-prefab-generation](../unity-head-prefab-generation/SKILL.md) skill for generation and [unity-mcp-orchestrator](../unity-mcp-orchestrator/SKILL.md) for Unity connection and method invocation. This workflow explicitly includes baseline maintenance, export replacement, database state updates, and qualification.

## Resolve inputs

- Read the selected batch, approval flags, Unity project directory, FBX folder, facial-rig folder, prefab folder, and collection folder from the live Review Library. Resolve project-relative folders inside that project.
- Prefer connected service tools. Otherwise use the existing local Toolchain API or the Review Library UI. For an API call, use the current page's control token and configured folder values. The reference lists the current endpoints.
- Start with all approved attempts in the selected batch. The default is Approved. Manual disapproval excludes an attempt. Quality results provide review evidence and do not gate export.
- Connect Unity MCP to the editor whose project path matches the Review Library. Open that project with its configured Unity version if necessary. Preserve unsaved work when changing scenes.
- Record a lightweight run receipt in the task workspace with the batch ID, selected attempt IDs, head IDs, project/folder paths, collection asset path/GUID/SHA-256, the ordered completed head IDs, export job ID, completed stages, per-head failures, and output paths. Reuse it when resuming.

## Execute in this order

1. **Export the collection.** Select the exact batch and execute **Export HeadPrefabCollection**. Wait for completion, import the resulting asset into Unity, and read its actual `CharacterLookDev.HeadPrefabCollection.Prefabs` references. Resolve their numeric head IDs using the asset filenames. Save this ordered membership before replacing FBXs.
2. **Open the workflow scene.** Open `Assets/PCRenderAssets/HighPolyPlayerAssets/HeadAssets/ApplyingHeadAssetImportSetting.unity`. Resolve its Step0, Step1, Step3, and Step4 components from this scene's roots. Check the database, folder, preset, and template assignments against the review destinations.
3. **Accept the pre-export baseline.** On `Step0.UpdateDatabase / HighPolyAssetStatePopulator`, execute **Maintenance - Accept Modified Assets As Baseline**. Scope its database operations as described in the reference. The method is `AcceptModifiedAssetsAsBaseline`; handle its normal confirmation dialog as part of the authorized step. Record completion before starting the export.
4. **Replace the exported heads.** In Review, select the frozen batch, enable **Replace existing exports (keep Unity references)**, and execute **Export Approved Heads**. Wait for the job to finish and collect each head's exported FBX and facial profile receipt. Reconcile approvals and attempt IDs with the frozen membership before submission. Keep missing or failed heads explicit.
5. **Mark the batch Modified.** After Unity finishes importing, use `HighPolyAssetStateDatabase.asset` under the same HeadAssets directory. Update selected successfully exported head IDs in `HeadFbxStates` to `HighPolyAssetStateDatabase.State.Modified`. Refresh their history against the new files using existing scanning/history logic. Save the database through Unity. Verify generation eligibility is restricted to the batch.
6. **Apply FBX settings.** Invoke `Step1.ApplyHeadAssetImportSetting / ApplyingHeadAssetImportSetting.ApplyHeadFBXImportSettings`. Wait for imports and verify the scene's assigned preset was applied to each batch FBX.
7. **Create corrected meshes.** Invoke `ApplyingHeadAssetImportSetting.CreateCorrectedHeadMeshes` on Step1. Its Inspector menu is misspelled **CreateCorrctedHeadMeshes**. Verify fresh corrected meshes and finite geometry for every processed head.
8. **Generate prefabs.** Invoke `Step3.CreateHeadPrefabs / CreatingHeadPrefabs.CreateHeadPrefabs`. Verify each generated prefab uses the matching corrected Head mesh, valid skin bones and bind poses, and its exported facial profile.
9. **Finish the collection and status.** Update the collection created in step 1 to reference the generated prefab assets in the saved head order. Preserve the collection GUID. On `Step4.MarkAsQualified / HighPolyAssetStatePopulator`, invoke `MarkAllNewlyAddedAsQualified` with eligibility restricted to successfully generated heads. Save and confirm those database entries are Qualified.
10. **Validate the result.** Check neutral skinning using isolated preview instances and inspect visible output and console errors. Report pose-validation coverage separately. For Character LookDev facial capture, continue with [unity-facial-animation-lookdev](../unity-facial-animation-lookdev/SKILL.md) using this batch's completed prefab receipt. The reference describes other pose-validation setups.

## Completion and recovery

Run dependent stages sequentially. When a head fails export or generation, retain its failure and exclude it from dependent processing and qualification. Continue independent successful heads where the existing tools support it. Report partial completion prominently.

A timed-out call may still be running. Inspect editor state, job receipts, logs, and output changes before retrying. Resume from the first incomplete stage using the frozen collection and job receipts. Never repeat baseline acceptance after replacement exports have begun. If collection membership cannot be reconciled with the selected batch, resolve that mismatch before modifying FBXs.

The collection exporter can skip missing assets. Do not silently redefine the batch as its successful subset. Report missing IDs, investigate supported asset lookup, and ask for direction only if the collection cannot be produced for the requested scope.

Follow the generation skill's workflow-specific Git rule for generated Unity assets. Leave those assets available for user review unless a separate commit was requested. Report the processed IDs, exported collection, export results, mesh/prefab counts, database changes, validation evidence, and exact failed or pending stages.
