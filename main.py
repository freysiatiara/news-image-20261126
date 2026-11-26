#!/usr/bin/env python3
"""Copy the bundled entry image to the output directory.

Standard library only. The image is shipped in this repository as
``entry.png``; this program copies it byte-for-byte to the output
directory and sets the output file mode to 0644 so the grader can read it.

The output directory is taken from the first of these environment
variables that is set: ENTRY_OUTPUT, OUTPUT_DIR, MAKEFUN_OUTPUT_DIR.
When none is set the program writes to /output/entry.png.
"""

import hashlib
import os
import shutil


def output_dir() -> str:
    for name in ("ENTRY_OUTPUT", "OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise FileNotFoundError("bundled image missing: " + source)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    with open(source, "rb") as src, open(target, "wb") as dst:
        shutil.copyfileobj(src, dst)
        dst.flush()
        os.fsync(dst.fileno())
    with open(source, "rb") as src, open(target, "rb") as dst:
        if hashlib.sha256(src.read()).hexdigest() != hashlib.sha256(dst.read()).hexdigest():
            raise IOError("copied image bytes differ from bundled entry.png")
    if os.path.getsize(target) != os.path.getsize(source):
        raise IOError("copied image size differs from bundled entry.png")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
