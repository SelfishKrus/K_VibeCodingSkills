"""Check the artifacts from one Character LookDev Capture all batches run."""

import argparse
import hashlib
import itertools
import json
import math
import struct
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def normalized(path):
    return path.replace("\\", "/").casefold()


def artifact(root, relative, size, checksum):
    path = (root / relative).resolve()
    require(path.is_relative_to(root), f"Artifact outside the run: {relative}")
    data = path.read_bytes()
    require(len(data) == size, f"Wrong file size: {relative}")
    require(hashlib.sha256(data).hexdigest() == checksum.lower(), f"SHA-256 mismatch: {relative}")
    return data


def verify(launch_file, manifest_file):
    launch = json.loads(launch_file.read_text(encoding="utf-8-sig"))
    manifest = json.loads(manifest_file.read_text(encoding="utf-8-sig"))
    root = manifest_file.resolve().parent
    require(launch["started"], "Unity did not start the requested capture")
    require(root.parent == Path(launch["output"]).resolve(), "Run is outside the launch directory")
    require(manifest["Phase"] == "Completed" and not manifest["Error"],
            f'{manifest["Phase"]}: {manifest["Error"]} ({len(manifest["Images"])} images)')
    require(normalized(manifest["SourcePreset"]) == normalized(launch["folder"] + "/Capture.asset"),
            "Manifest came from a different capture preset")
    require(normalized(manifest["SourceLookDevPreset"]) == normalized(launch["folder"] + "/LookDev.asset"),
            "Manifest came from a different LookDev preset")
    require(manifest["SourceScene"] == launch["scene"] and
            manifest["SourceDirectorId"] == launch["director_id"],
            "The capture scene or Timeline director changed")
    require(manifest["Prefabs"] == launch["prefab_paths"], "Captured prefab order differs from the collection")
    require(len(manifest["PrefabHashes"]) == len(manifest["Prefabs"]) and
            all(len(checksum) == 64 for checksum in manifest["PrefabHashes"]), "Incomplete prefab hashes")
    require(manifest["Frames"] == launch["frames"], "Captured Timeline frames differ from the launch plan")
    width, height = launch["width"], launch["height"]
    require((manifest["Width"], manifest["Height"]) == (width, height), "Capture dimensions changed")
    batch_size = launch["batch_size"]
    head_ids = [Path(path).name.split("_", 1)[0] for path in launch["prefab_paths"]]
    batch_count = math.ceil(len(head_ids) / batch_size)
    require(manifest["BatchSize"] == batch_size and manifest["BatchCount"] == batch_count,
            "Capture groups do not match the launch plan")
    require(manifest["IncludeLeftProfile"] and manifest["SourceLightingReady"],
            "Expected both views and verified source lighting")
    expected = set(itertools.product(range(1, batch_count + 1), range(len(launch["frames"])), (False, True)))
    seen = set()
    image_paths = set()
    for image in manifest["Images"]:
        key = image["Batch"], image["FrameIndex"], image["LeftProfile"]
        require(key in expected and key not in seen, f"Unexpected or duplicate sample: {key}")
        seen.add(key)
        batch, index, _ = key
        require(image["Frame"] == launch["frames"][index], f"Wrong Timeline frame: {key}")
        batch_heads = head_ids[(batch - 1) * batch_size:batch * batch_size]
        require(image["Heads"] == ", ".join(batch_heads), f"Unexpected heads in sample: {key}")
        require(image["EnvironmentVerified"] and image["VerifiedControlChannels"] > 0,
                f"Missing environment or facial control verification: {key}")
        relative = image["Image"]
        require(relative not in image_paths, f"Reused output path: {relative}")
        image_paths.add(relative)
        data = artifact(root, relative, image["Bytes"], image["Sha256"])
        require(data.startswith(b"\x89PNG\r\n\x1a\n") and data[12:16] == b"IHDR" and
                len(data) >= 24 and struct.unpack_from(">II", data, 16) == (width, height),
                f"Invalid PNG or dimensions: {relative}")
    require(seen == expected, f"Missing samples: {sorted(expected - seen)}")
    require(manifest["Reports"], "No HTML report recorded")
    report_images = 0
    paths = []
    for report in manifest["Reports"]:
        data = artifact(root, report["Path"], report["Bytes"], report["Sha256"])
        report_images += data.count(b"data:image/png;base64,")
        paths.append(str(root / report["Path"]))
    require(report_images == len(expected), "Unexpected number of embedded report images")
    return {
        "batch": launch["batch"],
        "heads": head_ids,
        "capture_groups": batch_count,
        "frames": launch["frames"],
        "images": len(seen),
        "width": width,
        "height": height,
        "minimum_verified_control_channels": min(image["VerifiedControlChannels"] for image in manifest["Images"]),
        "reports": paths,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("launch", type=Path)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.launch, args.manifest), indent=2))
    except (OSError, TypeError, ValueError, KeyError) as error:
        parser.exit(1, f"Capture verification failed: {error}\n")


if __name__ == "__main__":
    main()
