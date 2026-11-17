---
name: houdini-blink-comparison-report
description: Generate standalone HTML blink-comparison reports for CV Topo versus UV Match and hybrid on versus off, with synchronized blink controls and horizontal comparison rows. Use for generating or regenerating facial-topology/NLSJM review reports; this skill does not modify the fitting algorithm.
---

# Blink comparison report

Use [assets/comparison-view.html](assets/comparison-view.html) for the reusable comparison viewer. Preserve the project's evidence collection and metrics around it.

## Presentation contract

- Use a **two-column, two-row comparison**: UV Match in the left column and CV Topo in the right column; hybrid off in the top row and hybrid on in the bottom row. Keep both methods side by side at each hybrid setting, and keep each method in the same column. Do not hide a method or hybrid setting behind a selector.
- Use the same head, pose, camera, crop, scale, shading, and wireframe setting in every compared panel. Prefer smooth shading with native topology wireframe for this project.
- Render skin in neutral dark gray (base RGB 110, 110, 110; #6e6e6e) in future captures, with identical lighting and readable wireframe in all panels. Keep eye materials distinct. Existing validated captures may retain their original color when republished; do not recolor them or overwrite their evidence hashes.
- Drive all panels with one blink slider: open, 1/4 closed, 1/2 closed, 3/4 closed, fully closed. The supplied viewer plays these five captured samples forward/backward; label it as sampled animation. Do not crossfade images or invent unvalidated intermediate geometry.
- Keep both columns intact on narrow screens with horizontal scrolling. Before/after results, when available, belong in separate two-by-two blocks with the same method columns and hybrid rows.
- Default to current native-skinned results. Offer previous results, the final fitting target, and the main NLS stage only when evidence exists. Clearly label static full-blink targets; do not animate a static target with changing blink labels.
- Show failures in their original columns with the actual reason. Never substitute a different head, method, or previous result for a missing current result.

## Evidence and regeneration

1. Identify the report generator and latest validation manifest in the project. Discover the source-head inventory from that manifest and check it against the intended FBX folder; do not hard-code a head list.
2. Reuse captured results only after checking the relevant source FBX, frozen geometry, implementation, settings, and evidence hashes. A presentation-only regeneration does not require rerunning the fitter when these still match. If they do not match, label the evidence stale and obtain fresh results using the project's existing validation workflow.
3. Retain per-head metrics and provenance. Separate target/implementation correctness, regression, and absolute visual/contact quality. A successful cook or a small frontal opening does not prove a smooth or collision-free blink.
4. Build the viewer with the data schema below and include coverage, limitations, and links to the evidence record. Preserve existing diagnostics and before/after evidence rather than discarding them for layout convenience.
5. Verify every head and all four panels across the available poses, slider endpoints/intermediate samples, playback, static-stage controls, and failure states. Inspect the rendered page when browser access permits. If local-file browsing is blocked, do not bypass the restriction; deliver the file and explicitly distinguish controller checks from browser rendering.

## Viewer integration

The asset is a fragment containing scoped CSS, viewer controls, and a controller. Replace its two tokens once, in one pass:

- `__BLINK_DATA__`: a JSON object keyed by discovered head ID.
- `__BLINK_LABELS__`: a JSON object with keys `uv_off`, `uv_on`, `candidate` (CV off), `cv_on`.

For each head/configuration, provide either `{ "error": "reason" }` or:

```json
{
  "after": { "open": "data:image/jpeg;base64,...", "quarter": "...", "half": "...", "three_quarter": "...", "closed": "..." },
  "before": { "open": "...", "closed": "..." },
  "target": "data:image/jpeg;base64,...",
  "nls": "data:image/jpeg;base64,...",
  "metrics": {
    "after": { "closed": { "opening_mm": 0.0, "lower_3d_mm": 0.7 } },
    "before": {}
  }
}
```

`before`, `target`, `nls`, and individual metrics are optional. Additional runtime poses may use `left_only`, `right_only`, `gaze_open`, `gaze_closed`, `closed_yaw-15`, `closed_yaw15`. Missing images must remain explicit. Embed local images as data URIs for a portable report; use JSON serialization with `<` escaped as `\u003c` inside scripts. Do not interpolate source text into HTML without escaping it.

In FacialExpOpt, `houdini/tests/report_smoothed_nls_target.py` performs evidence checks and embeds the versioned skill asset under `houdini/report_skill/houdini-blink-comparison-report`. Use that existing generator for the current smooth-target report. Keep the installed personal skill and the repository copy identical when updating this workflow.
