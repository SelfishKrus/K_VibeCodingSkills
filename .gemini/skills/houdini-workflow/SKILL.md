---
name: houdini-workflow
description: Use for Houdini scene, HDA, VEX, baking, wiring, layout, time-dependency, crash-recovery, or node-network work, including Git handling for .hip, .hiplc, .hipnc, .hda, .hdalc, and .hdanc files. Do not use for unrelated Unity-only or generic 3D tasks.
---

# Houdini workflow

Follow the active global and project approval boundaries before changing files or Houdini state.

## Session recovery

- If the active Houdini session crashes and its MCP port is unreachable, continue the work with `hython`.

## Implementation choices & time dependencies

- Prefer VEX for Houdini code. Use Python only when the workflow requires it or it provides a clear, justified performance advantage.
- Limit baking to the required frames, geometry, attributes, channels, and resolution. Cache reusable upstream results, avoid recooking unchanged nodes, batch safe operations, and profile before optimizing.
- Prevent timeline scrubbing from unnecessarily recooking or rebaking time-independent branches. Remove unintended time dependencies and, where appropriate, isolate static work before expensive processing with a `Time Shift` at an explicit constant frame or a validated cache while preserving intentional animation and simulation dependencies.
- Verify by scrubbing across frames that static work does not repeat and time-dependent outputs still update correctly; report when this cannot be verified.

## Binary Git checkpoint

- Before modifying a `.hip`, `.hiplc`, or `.hipnc` scene, inspect its Git status.
- If the target scene is already modified, disclose in the pre-execution approval summary that its existing binary state will be captured in a local baseline commit.
- After approval and before editing the scene, stage only the affected pre-existing Houdini scene files and commit them with `[chore] houdini - checkpoint pre-existing scene changes`.
- If task changes are already mixed into a previously modified Houdini binary and separation is impossible, commit the entire affected binary in the task commit and clearly disclose the mixed content. Do not skip it solely because it contains pre-existing binary changes.
- Never include unrelated files. A checkpoint or mixed-binary commit never authorizes pushing or publishing.

## Saving and committing

- Save the active Houdini scene after every modification made through Houdini or an MCP server, and save it again immediately before committing.
- Save every modified digital asset definition back to its `.hda`, `.hdalc`, or `.hdanc` library.
- Include all task-specific Houdini scene and asset-library changes in the same task commit.

## Wiring & module boundaries

- **Houdini Geometry**: For every Geometry object (`geo`) whose SOP network you create or edit, create or reuse a real Output SOP (`output`) for the final geometry. Wire the final `OUT_<stage>` Null into it. Before saving, verify the node type, connection and cooked result. A Null or display flag alone is insufficient. Preserve existing output indices and additional outputs. Check for duplicate primary outputs and confirm the intended final stream reaches the primary output.
- Route each stage's result to a Null node named `OUT_<stage>` (for example, `OUT_XXXX` with a descriptive stage name).
- Group each logical module into a clearly named subnet unless doing so would break behavior, interfaces, or references. Use named network boxes (frames) to organize related nodes and wiring, and update and verify affected paths after subnetting.
- Prefer direct wires within SOP networks and explicit inputs/outputs between subnets or HDAs. When it improves wiring clarity, pass inputs through a subnet unchanged without modifying data solely to tidy connections.
- Use `Object Merge` only for external imports or documented cases where wiring is impractical. Place imports at module entries, name them `IN_<source>`, and reference stable `OUT_<stage>` nodes.
- Reuse imported streams through wires; avoid duplicate imports and hidden geometry references when wired inputs are available.
- Preserve and verify geometry, transforms, attributes, groups, packing, and time dependencies when rewiring, keeping the main geometry flow traceable through visible wires.

## Node layout & visual verification

- Lay out affected nodes compactly in dependency/cook order from top to bottom, with sources above consumers and final outputs at the bottom. Derive placement from actual connections; keep intentional feedback loops distinct and labeled.
- Use the smallest spacing that keeps node names, displayed comments, ports, and wires readable at a practical working zoom, accounting for visible text and annotation bounds rather than node bodies alone. Increase spacing locally where needed instead of spreading out the entire network.
- Align sequential chains vertically and keep parallel branches in nearby columns converging close to their consuming node. Keep logical stages tightly grouped with modest inter-stage gaps; avoid excessive column widths, long empty wire runs, and oversized network boxes.
- Keep network boxes in the same network visually separate with a small gap between outer bounds, and recheck box boundaries after final layout and resizing.
- Add concise comments or sticky notes for non-obvious scripts and networks (purpose, key inputs/outputs, assumptions) placed close to the nodes they explain with clearance so names and comments remain unobstructed by nodes, wires, box titles, or sticky notes. Minimize wire crossings and use reroute dots where they improve readability without adding unnecessary space.
- Finish layout after all nodes and connections are in place, including inside affected subnets. Treat automatic layout as a starting point and tighten excessive spacing. Preserve unrelated user layouts and never alter wiring, parameters, or behavior solely for appearance.
- Before saving and reporting completion, visually inspect each affected network at a readable working zoom and as an overview, fixing overlaps, obscured text, excess empty space, or dependency-order violations. If visual inspection is unavailable, check positions and connections programmatically and report that text readability remains unverified.
