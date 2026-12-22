#!/usr/bin/env python3
"""Miso on the Night Shift: one 1024x1024 picture of a cat cashier at 3 a.m.

Copies the bundled original illustration to /output/entry.png, the path the
grader reads. Standard library only, deterministic.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "assets" / "entry.png"
OUTPUT = Path("/output/entry.png")


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"missing bundled image: {SOURCE}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"wrote {OUTPUT} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
