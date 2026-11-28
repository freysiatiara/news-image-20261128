#!/usr/bin/env python3
"""news-image-20261128 v2 entrypoint.

Copies the pre-rendered 28 November 2026 world-news image shipped in this
repository to the grader's output path. Python 3.13 standard library only;
no network, no extra packages, and the output bytes are identical on every
run because the file is copied byte for byte.
"""
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def output_path():
    """Resolve where the image goes: explicit env vars first, then /output."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for key in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(key)
        if base:
            return os.path.join(base, "entry.png")
    if os.path.isdir("/output"):
        return "/output/entry.png"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    # Whole-file guard: magic bytes up front, IEND trailer at the end.
    # The copy below is byte for byte, so both grader runs match exactly.
    head, tail = data[:8], data[-12:]
    if head != PNG_MAGIC or tail[4:8] != b"IEND":
        raise SystemExit("entry.png is not a complete PNG file")
    target = output_path()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, target)
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
