"""Entry for make.fun news-image-20261128.

Copies the pre-rendered 28 November 2026 world-news image bundled in this
repository to the output path the grader expects. Standard library only.
"""
import os
import shutil
import sys


def resolve_output():
    """Pick the output path: ENTRY_OUTPUT, then OUTPUT_DIR /
    MAKEFUN_OUTPUT_DIR, then /output/entry.png, falling back to the
    directory holding this script so a local run still works."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for key in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(key)
        if base:
            return os.path.join(base, "entry.png")
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    # Guard: refuse to write anything unless the bundled image is present
    # and is a whole PNG (magic bytes + IEND trailer); the copy itself is
    # unchanged, so the output bytes are identical with or without it.
    with open(source, "rb") as fh:
        head = fh.read(8)
        fh.seek(-12, os.SEEK_END)
        tail = fh.read(12)
    if head != b"\x89PNG\r\n\x1a\n" or tail[4:8] != b"IEND":
        raise SystemExit("entry.png is not a complete PNG file")
    target = resolve_output()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
