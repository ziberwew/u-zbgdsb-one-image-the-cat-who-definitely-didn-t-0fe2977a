#!/usr/bin/env python3
"""The Cat Who Definitely Didn't Touch the Sofa.

Writes exactly one image: an orange cat sitting upright beside a teal
sofa, wearing a halo and a face of complete innocence, while the sofa
tells another story -- claw tears bursting with stuffing on both arms,
a cat-shaped dent full of orange fur on the seat cushion, a toppled
yellow cushion on the rug, drifting fur tufts, a tilted picture frame,
a loose thread trailing from the torn armrest to the cat's paw, and a
puff of stuffing still stuck to the cat's cheek.

The illustration ships in this repository as entry.png (1024x1024).
This program only copies it to the output directory, using nothing
but the standard library.
"""

import os
import shutil
import sys
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def output_dir() -> Path:
    """Where the graded image must land.

    $MAKEFUN_OUTPUT_DIR wins; otherwise /output if it exists or can be
    created; otherwise the current directory.
    """
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
    except OSError:
        return Path.cwd()
    return default


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"missing image asset: {source}", file=sys.stderr)
        return 1
    with source.open("rb") as fh:
        if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            print(f"asset is not a PNG: {source}", file=sys.stderr)
            return 1

    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    if source.resolve() != dest.resolve():
        shutil.copyfile(source, dest)
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
