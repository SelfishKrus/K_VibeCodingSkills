# Project workflow details

Verified against the local FootballNGProduction project on 20 November 2026. Recheck method signatures and scene assignments in the project selected by the Review Library.

## Review service

The current service is at `http://127.0.0.1:18820`. Discover the active service rather than assuming this port when another instance is in use. Current sources live under `C:/Users/WIN10/Desktop/FacialExpOpt/houdini/ui`.

| Operation | Endpoint | Inputs |
| --- | --- | --- |
| Read records | GET /api/library | Filter by the exact batchFolder, falling back to batch for legacy records |
| Export collection | POST /api/rig-collection | batch, unity_project, fbx_folder, prefab_folder, collection_folder |
| Export heads | POST /api/rig-export | batch, unity_project, fbx_folder, profile_folder, replace_existing=true |
| Poll export | GET /api/rig-export-status?job=... | Job identifier returned by export |

POST calls use the service's current `X-Toolchain-Token`, matching Origin, and JSON content type. Obtain the token from the application's own initialization through supported inspection. Keep it out of reports and logs. Re-read it after a service restart. UI values may differ from server defaults.

The export response starts a job. Poll through completion and inspect per-head results. A successful request or completed job can contain failed heads. Check file hashes and stable Unity .meta GUIDs using the existing receipts. Resolve duplicate collection filenames using the existing collection and its verified membership when resuming, or a unique task-specific destination folder for a new run. Preserve existing collections.

The first collection may reference existing FBXs or prefabs. Read actual asset paths through AssetDatabase and derive IDs from the filename prefix before the first underscore. Check unique numeric IDs against approved heads in the frozen batch. After generation, replace those references with matching generated prefabs and save this same collection asset. A successfully exported collection alone does not prove prefabs were generated.

## Scene and database

Scene and database are under `Assets/PCRenderAssets/HighPolyPlayerAssets/HeadAssets`.

| Object | Component | Relevant members |
| --- | --- | --- |
| Step0.UpdateDatabase | HighPolyAssetStatePopulator | Database, HeadFbxFolder, HeadTextureFolder, AcceptModifiedAssetsAsBaseline |
| Step1.ApplyHeadAssetImportSetting | ApplyingHeadAssetImportSetting | StateDatabase, HeadFBXFolder, HeadFBXPreset, CorrectedFBXFolder, TemplateMesh, TemplateSKM |
| Step3.CreateHeadPrefabs | CreatingHeadPrefabs | StateDatabase, HeadFBXFolder, HeadPrefabFolder, FacialRigFolder, CreateHeadPrefabs |
| Step4.MarkAsQualified | HighPolyAssetStatePopulator | Database, MarkAllNewlyAddedAsQualified |

`HeadFbxStates` is a serialized dictionary keyed by string head ID. State values currently are Qualified=0, NewlyAdded=1, Unqualified=2, Modified=3. Use enum names in C# rather than raw YAML edits. `ShouldProcessHeadFbx(id)` returns true for NewlyAdded or Modified.

Verify Step0, Step1, Step3, and Step4 reference the intended `HighPolyAssetStateDatabase.asset`. Apply changes through Undo.RecordObject, the existing dictionary/API, EditorUtility.SetDirty, and AssetDatabase.SaveAssets. Inspect outputs and console after each call because methods can catch exceptions and return normally.

The two Step1 methods are nonpublic. Invoke the actual methods through Unity MCP execute_code with public and nonpublic instance reflection as shown in the generation skill. Use the exact scene components and restore any temporary assignments.

## Scope global maintenance actions

Baseline acceptance only visits current Modified entries. It updates hashes/signatures, marks those entries Qualified, and can collapse the pending Modified history record. It also processes modified textures. NewlyAdded entries are untouched. Thus it does not initialize missing database entries or clear all eligible heads.

The final method named `MarkAllNewlyAddedAsQualified` actually marks both NewlyAdded and Modified entries Qualified in both FBX and texture dictionaries. It does not inspect generated prefabs or evaluate facial poses.

Keep these operations within the requested FBX batch. Prefer an in-memory database clone whose state and history dictionaries contain only the selected FBX IDs, with empty texture dictionaries. Ensure the history objects are deeply copied before mutation. Temporarily assign it to the relevant component, execute the existing method, and merge only the selected FBX state/history results into the real database. Restore the original component reference and dispose of the clone in finally. A clone should not become a persistent scene dependency.

For generation, Step1 and Step3 must share a database view where only selected exported heads are eligible. If unrelated heads remain NewlyAdded/Modified after baseline acceptance, use the same scoped-copy mechanism. Persist the requested selected entries as Modified in the actual database, and restore temporary scene assignments after execution. Do not qualify unrelated heads just to exclude them.

For absent entries or stale history after replacement, reuse the populator's existing FBX scan/history logic in the scoped view. Its current private `ScanHeadFbx` populates FBX states/history, while public `ScanAndUpdateStates` also scans textures. Merge selected IDs only. Explicitly set the selected successfully exported IDs to Modified afterward. Missing source FBXs remain failures.

At completion, merge qualification for heads whose requested generation steps succeeded. Preserve failed heads as Modified and include their reason in the result. Qualification records workflow completion, and pose results should be reported independently.

## Asset checks

- Import settings use the scene's assigned preset. The current production preset disables animation import, so rest orientation must survive without animation clips.
- Corrected meshes must exist at the paths consumed by CreatingHeadPrefabs. That method derives them from prefab paths by replacing HeadPrefabs with CorrectedHeadMeshes and .prefab with .asset.
- Verify a stage actually updated or produced its output using logs, receipts, timestamps, dependency changes, or hashes. An older asset's existence alone is insufficient.
- Each prefab must reference its matching corrected mesh. Check finite vertex data, plausible neutral bounds, matching bones/bind poses, and non-null bones.
- Match the exported facial profile by head ID. Multiple matching profiles cause the current generator to leave the profile empty. Record and resolve this before claiming facial-animation readiness.
- Inspect isolated neutral instances for neck-boundary continuity, collapsed geometry, incorrect orientation, and mouth/eye component placement. Restore temporary instances and scene assignments after inspection.
- Materials and textures must already be available to the generator. The requested sequence omits Step2.CreateHeadMaterials and texture import. Report a missing dependency and obtain the needed assets or specific authorization for those additional stages.

## Optional pose validation

The core workflow ends with generated prefabs and refreshed database status. For a request that also includes pose validation, inspect the project's existing CharLookDev workflow, assigned animation clips, facial profile driver, and available validation helpers. Resolve a concrete pose source from the request or project configuration. If none is available, ask for the clip or pose preset while completing independent prefab work.

Use the generated collection in a temporary look-dev setup or isolated preview scene. Record clip/preset identity, normalized time or driver values, view/camera, head ID, and observations. At minimum sample neutral, mouth open, partial/full blink, and independent eye closure when those controls are supported by the actual rig. Add supplied poses as requested. Capture evidence and flag teeth/tongue clipping, neck seams, eyelid deformation, and missing eye components explicitly.

Exercise the project's runtime animation/face driver so validation observes the actual skinning path. A prefab's existence or Qualified database status is insufficient evidence of pose quality. Do not invent pose APIs or silently substitute hand-moved vertices. Restore temporary animation controls and scene state after capture. Report unavailable poses and failed samples explicitly, and preserve the user's approval decisions regardless of automated visual metrics.

## Scope of skill validation

Skill creation was checked against the scene's serialized component assignments, the C# implementations, and the current review export code. Running a real export, baseline acceptance, Unity generation, and expression playback requires a separately requested batch execution.
