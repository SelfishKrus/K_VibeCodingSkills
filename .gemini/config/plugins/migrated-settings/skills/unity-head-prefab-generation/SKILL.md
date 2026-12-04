---
name: unity-head-prefab-generation
description: Generate LOD2 head prefabs in the FootballNGProduction Unity project through its existing import-settings, corrected-head-mesh, and prefab-generation scene workflow. Use when asked to turn imported head FBXs into head prefabs or run these generation steps through Unity MCP.
---

# Unity head prefab generation

Run the project's existing LOD2 workflow through Unity MCP. Apply the available `unity-mcp-orchestrator` skill for connection, editor-state, and console handling. This skill creates Unity assets; creating or editing the skill itself does not authorize running the asset pipeline.

## Git handling

Do not stage or create local Git commits for assets generated or modified by this workflow, including corrected head meshes, head prefabs, hair attachment data, FBX import settings, and associated `.meta` files. Leave these outputs in the working tree for user review. This is a workflow-specific exception to general automatic-commit conventions; commit these assets only if the user separately and explicitly requests it. Preserve existing staged changes and Git history. Report changed asset paths and validation results, noting that generated assets were left uncommitted.

## Project and scene

Default project: `D:/GalaSportsProjects/totalfootballproduction_2026_10/FootballNGProduction`. Confirm the connected Unity project's actual path before acting; use the project explicitly requested by the user when different.

Open `Assets/PCRenderAssets/HighPolyPlayerAssets/HeadAssets/ApplyingHeadAssetImportSetting.unity` through Unity MCP. Resolve components from this scene's roots rather than a global object search across loaded scenes. Preserve unsaved work before switching scenes; do not discard it or silently save unrelated edits. Run in Edit mode after compilation and asset imports have settled.

The required sequence is:

| Order | Scene GameObject | Component | Context-menu label | C# method |
| --- | --- | --- | --- | --- |
| 1 | `Step1.ApplyHeadAssetImportSetting` | `ApplyingHeadAssetImportSetting` | `ApplyHeadFBXImportSettings` | `ApplyHeadFBXImportSettings` |
| 2 | `Step1.ApplyHeadAssetImportSetting` | `ApplyingHeadAssetImportSetting` | `CreateCorrctedHeadMeshes` | `CreateCorrectedHeadMeshes` |
| 3 | `Step3.CreateHeadPrefabs` | `CreatingHeadPrefabs` | `CreateHeadPrefabs` | `CreateHeadPrefabs` |

`CreateCorrctedHeadMeshes` is the existing menu-label typo. The callable method is spelled `CreateCorrectedHeadMeshes`.

## Establish the batch

- Inspect the assigned scene fields before executing: Step1's `StateDatabase`, `HeadFBXFolder`, `HeadFBXPreset`, `CorrectedFBXFolder`, `TemplateMesh`, and `TemplateSKM`; Step3's `StateDatabase`, `HeadFBXFolder`, `HeadPrefabFolder`, and optional `FacialRigFolder`.
- Use the assigned import preset and neck template. Default asset folders are under `Assets/PCRenderAssets/HighPolyPlayerAssets/HeadAssets`: `HeadFBXs`, `CorrectedHeadMeshes`, `HeadPrefabs`, and `FacialRigs`. Resolve actual assignments rather than overwriting them with defaults.
- Enumerate the FBXs in the assigned folder and record the IDs for which the assigned database's `ShouldProcessHeadFbx(id)` returns true. In `HighPolyAssetStateDatabase`, `NewlyAdded` and `Modified` are eligible; `Qualified` and `Unqualified` are excluded. An empty eligible batch is a no-op, not successful asset generation.
- Confirm Step1 and Step3 resolve the same intended batch. Respect a narrower user-requested batch; do not process other eligible heads accidentally. If needed, use an in-memory database copy to restrict eligibility and restore the original assignments afterward, without editing the persistent database.
- Confirm expected corrected-mesh and prefab paths before running. `CreatingHeadPrefabs` derives the corrected mesh path from the prefab path by replacing `HeadPrefabs` with `CorrectedHeadMeshes` and `.prefab` with `.asset`; preserve this relationship for isolated output folders too.

This skill covers the three listed operations. Database scan/baseline maintenance, texture import, material generation, Houdini export, marking heads qualified, and replacing a CharLookDev collection are separate work and require the user's task to include them. Do not reset the database to manufacture an eligible batch.

## Execute the existing implementations

Use the scene components' context actions or invoke their actual methods through Unity MCP `execute_code`. Do not rewrite the neck blend, substitute a simplified prefab generator, or add permanent editor scripts just to invoke these actions.

The two Step1 methods are nonpublic. For example, after resolving and validating the target component:

```csharp
var flags = System.Reflection.BindingFlags.Instance
    | System.Reflection.BindingFlags.Public
    | System.Reflection.BindingFlags.NonPublic;
var method = component.GetType().GetMethod(methodName, flags);
if (method == null) throw new System.MissingMethodException(methodName);
try { method.Invoke(component, null); }
catch (System.Reflection.TargetInvocationException error)
{ throw error.InnerException ?? error; }
```

Set `methodName` to the C# method from the table. Run and verify one stage at a time, in order. `CreatingHeadPrefabs.CreateHeadPrefabs()` is public and may be called directly.

After each stage, wait for Unity to settle and check the console and expected assets. If an MCP call times out, inspect completion and the outputs before retrying: execution may still be running in Unity. Stop dependent stages when a stage fails; report completed, failed, and unattempted heads. Do not retry a failing generation loop blindly.

## Verify the generated assets

1. After import settings: confirm the eligible FBXs use the scene preset's intended settings, including animation and skin-weight settings. The production preset disables animation import, so joint rest orientation must survive without animation clips.
2. After corrected meshes: confirm a newly created or updated mesh exists for each eligible head at the expected path. Check finite vertices and plausible neutral bounds. A pre-existing asset alone does not prove this stage ran.
3. After prefabs: confirm each requested prefab was created or updated and references the expected corrected Head mesh. Verify non-null bone references, matching bone/bind-pose counts, required scripts, and the expected facial profile assignment when a matching profile is available. The generator can catch per-head exceptions and continue, so returning from the method is not an all-head success signal.
4. Instantiate generated prefabs in an isolated preview scene for neutral skinning checks, then clean up the temporary instances. Inspect orientation, compact geometry, and the `Hair Placeholder` parent and transform relative to `DHIhead:head`. Keep the generator's own root-reset and pose-cache behavior intact.

When comparison with a known-good batch is requested, the established collection is `Assets/PCRenderAssets/CharacterSharedModules/MHRigLogic/Editor/HeadPrefabCollection_FacialExpOptValidation/HeadPrefabCollection.asset`. Compare its assigned prefabs without replacing the collection. Distinguish anatomy-dependent fitted transforms from fixed pipeline requirements; do not force every skeleton to a fixed bone count or copy one head's Hair Placeholder transform into every head.

Report separate counts for corrected meshes and prefabs, the processed IDs, failures and console evidence, output paths, and verification limits. Successful generation and neutral skinning do not establish runtime expression quality or authored hair-attachment correctness. Report reference-specification mismatches explicitly when found.
