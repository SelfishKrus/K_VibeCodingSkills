#!/usr/bin/env python3
"""Split an inspected turnaround into three registered PNGs without resampling."""

import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageColor


def split_turnaround(args):
    source_path = args.sheet.resolve(strict=True)
    source_hash = hashlib.sha256(source_path.read_bytes()).hexdigest()
    with Image.open(source_path) as loaded:
        source = loaded.convert("RGBA")
    width, height = source.size
    views = dict(front=args.front, side=args.side, back=args.back)
    previous_right = 0
    for name, (left, right, axis) in views.items():
        if not 0 <= left <= axis < right <= width:
            raise ValueError(f"{name}: require 0 <= LEFT <= AXIS < RIGHT <= {width}")
        if left < previous_right:
            raise ValueError("View strips must be ordered front, side, back without overlap")
        previous_right = right
    if args.padding < 0:
        raise ValueError("Padding cannot be negative")
    if args.background_x is not None and not 0 <= args.background_x < width:
        raise ValueError("Background column is outside the source")

    extent = max(max(axis - left, right - axis) for left, right, axis in views.values())
    canvas_width = args.canvas_width if args.canvas_width is not None else 2 * (extent + args.padding)
    if canvas_width <= 0:
        raise ValueError("Canvas width must be positive")
    center = canvas_width // 2
    offsets = {name: center + left - axis for name, (left, _, axis) in views.items()}
    for name, (left, right, _) in views.items():
        if offsets[name] < 0 or offsets[name] + right - left > canvas_width:
            raise ValueError(f"Canvas width would clip {name}; increase --canvas-width")

    background_color = ImageColor.getcolor(args.background, "RGBA")
    background = Image.new("RGBA", (canvas_width, height), background_color)
    if args.background_x is not None:
        # Copy a clean background pixel along each row, without interpolation.
        column = source.crop((args.background_x, 0, args.background_x + 1, height))
        for x in range(canvas_width):
            background.paste(column, (x, 0))

    output_dir = args.output_dir.resolve()
    character_name = args.character_name
    if character_name is not None and (
        not character_name.strip()
        or character_name != character_name.strip()
        or character_name.endswith(".")
        or any(char in '<>:"/\\|?*' or ord(char) < 32 for char in character_name)
    ):
        raise ValueError("Character name must be a filesystem-safe name, not a path")
    filenames = {
        name: f"{character_name}_{'left' if name == 'side' else name}.png"
        if character_name is not None else f"{name}.png"
        for name in views
    }
    targets = [output_dir / filenames[name] for name in views]
    manifest_path = output_dir / "split-manifest.json"
    for target in [*targets, manifest_path]:
        if target.exists():
            raise FileExistsError(f"Refusing to overwrite {target}; choose a new output directory")
        if target == source_path:
            raise ValueError("Output cannot replace the source")
    output_dir.mkdir(parents=True, exist_ok=True)

    manifest = {
        "source": str(source_path),
        "source_sha256": source_hash,
        "source_size": [width, height],
        "canvas_size": [canvas_width, height],
        "axis_x": center,
        "scale": 1,
        "background": {"sample_x": args.background_x, "solid_rgba": list(background_color)},
        "views": {},
    }
    for name, (left, right, axis) in views.items():
        crop = source.crop((left, 0, right, height))
        output = background.copy()
        offset = offsets[name]
        output.paste(crop, (offset, 0))
        path = output_dir / filenames[name]
        # Exclusive creation protects prior work even if another process writes it.
        with path.open("xb") as stream:
            output.save(stream, format="PNG")
        with Image.open(path) as saved:
            if saved.size != (canvas_width, height):
                raise RuntimeError(f"Unexpected saved dimensions: {path}")
            saved_crop = saved.convert("RGBA").crop((offset, 0, offset + right - left, height))
            difference = ImageChops.difference(crop, saved_crop)
            if any(channel.getbbox() is not None for channel in difference.split()):
                raise RuntimeError(f"Source pixels changed: {path}")
        manifest["views"][name] = {
            "file": path.name,
            "source_box": [left, 0, right, height],
            "source_axis_x": axis,
            "destination_xy": [offset, 0],
            "pixel_match_verified": True,
        }
    with manifest_path.open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, indent=2)
        stream.write("\n")
    return manifest_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sheet", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--character-name", help="Character filename prefix; the side crop is named left")
    for name in ("front", "side", "back"):
        parser.add_argument(f"--{name}", type=int, nargs=3, required=True, metavar=("LEFT", "RIGHT", "AXIS"))
    parser.add_argument("--canvas-width", type=int, help="Shared width; defaults to the largest extent plus padding")
    parser.add_argument("--padding", type=int, default=24, help="Margin per side when width is calculated")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--background-x", type=int, help="Clean source column to extend across padding")
    group.add_argument("--background", default="#f2f2f2", help="Solid padding color (default: #f2f2f2)")
    args = parser.parse_args()
    try:
        manifest = split_turnaround(args)
    except (ValueError, OSError, RuntimeError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(f"Saved three registered PNGs and {manifest}")


if __name__ == "__main__":
    main()
