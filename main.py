#!/usr/bin/env python3
"""Copy the committed entry image to the grader output locations.

The r2 entry is a wide tabletop scene: a grey cat sits upright like a
statue, staring at the camera, beside a large tipped red mug. A glossy
coffee spill spreads from the mug and a trail of wet paw prints leads
from the spill straight to the cat's front paws. He clearly did not
knock over that mug. The paw prints say otherwise.
"""
import os
import shutil
import sys
from pathlib import Path


def candidate_sources():
    here = Path(__file__).resolve().parent
    return [here / "entry.png", Path.cwd() / "entry.png"]


def main():
    source = next((p for p in candidate_sources() if p.is_file()), None)
    if source is None:
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    if source.stat().st_size == 0:
        print("entry.png is empty", file=sys.stderr)
        return 1
    with source.open("rb") as handle:
        signature = handle.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        print("entry.png does not start with a PNG signature", file=sys.stderr)
        return 1
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir) / "entry.png")
    targets.append(Path("/output/entry.png"))
    targets.append(Path("./output/entry.png"))
    copied = 0
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.resolve() != source.resolve():
                shutil.copyfile(source, target)
            copied += 1
            print(f"wrote {target} ({target.stat().st_size} bytes)")
        except OSError as exc:
            print(f"skip {target}: {exc}", file=sys.stderr)
    return 0 if copied else 1


if __name__ == "__main__":
    raise SystemExit(main())
