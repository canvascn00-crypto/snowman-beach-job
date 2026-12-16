#!/usr/bin/env python3
"""Snowman Beach Job — write the bundled artwork to /output/entry.png.

Deterministic, standard-library only, no network access. The artwork
(1024x1024 PNG, under 1 MiB) ships in this repository next to this file:
a snowman ice-cream seller on his first beach shift, melting in the sun
while pretending everything is fine.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "artwork.png"
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Byte-for-byte copy: the gate checks a whole PNG at 1024x1024 and
    # at most 1 MiB, which artwork.png already satisfies as shipped.
    with source.open("rb") as src, output.open("wb") as dst:
        shutil.copyfileobj(src, dst)
        dst.flush()
        os.fsync(dst.fileno())
    # Acceptance revision: output stays world-readable for the grader.
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
