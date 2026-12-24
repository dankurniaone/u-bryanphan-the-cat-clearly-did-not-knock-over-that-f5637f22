"""Copy the finished entry image to the output directory.

The picture is a composite of freely licensed photographs with a
digitally painted coffee spill and paw prints. See README.md for the
sources and licenses. Nothing here generates or edits the image; the
script only delivers the file the grader expects.
"""

import os
import shutil
from pathlib import Path


def output_dirs():
    """Yield candidate output directories, most specific first."""
    seen = set()
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.extend([Path("/output"), Path("output")])
    for candidate in candidates:
        key = str(candidate)
        if key not in seen:
            seen.add(key)
            yield candidate


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"entry.png not found beside main.py: {source}")

    written = []
    for directory in output_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.png"
            shutil.copyfile(source, target)
            written.append(str(target))
        except OSError:
            # A read-only or missing candidate should not stop the others.
            continue

    if not written:
        raise RuntimeError("could not write entry.png to any output directory")
    print("wrote " + ", ".join(written))


if __name__ == "__main__":
    main()
