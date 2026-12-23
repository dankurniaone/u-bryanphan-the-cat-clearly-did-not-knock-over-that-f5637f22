"""Publish the Cat Mug artwork (grey cat, tipped red mug, paw-print trail)
to the output locations."""
import os, shutil, sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

def locate_artwork():
    for place in (Path(__file__).resolve().parent, Path.cwd()):
        if (place / "entry.png").is_file():
            return place / "entry.png"
    return None

def check_artwork(path):
    if path.stat().st_size == 0:
        raise ValueError(f"{path} is empty")
    with path.open("rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise ValueError(f"{path} lacks a PNG signature")

def output_targets():
    targets = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        targets.append(Path(configured) / "entry.png")
    targets += [Path("/output/entry.png"), Path.cwd() / "output" / "entry.png"]
    return list({target.resolve(): target for target in targets}.values())

def main():
    source = locate_artwork()
    if source is None:
        print("entry.png not found beside main.py or in the cwd", file=sys.stderr)
        return 1
    try:
        check_artwork(source)
    except (OSError, ValueError) as problem:
        print(f"unusable artwork: {problem}", file=sys.stderr)
        return 1
    delivered = 0
    for target in output_targets():
        try:
            if target.resolve() == source.resolve():
                print(f"already in place: {target}")
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
                print(f"wrote {target} ({source.stat().st_size} bytes)")
        except OSError as problem:
            print(f"could not write {target}: {problem}", file=sys.stderr)
            continue
        delivered += 1
    return 0 if delivered else 1

if __name__ == "__main__":
    raise SystemExit(main())
