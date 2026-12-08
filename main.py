#!/usr/bin/env python3
"""make.fun entry: One Packet, One Genius Upgrade.

Running this script produces one short text file, /output/entry.txt,
holding the entry line for the bounty.
"""

import os
import pathlib

# The entry itself: one plain string, so the output line is exactly
# what was written — no joining, no surprises.
ENTRY_LINE = (
    "Drop a jammy six-minute egg into the broth, swirl in a knob of butter, "
    "and shower spring onions — the fifty-cent packet just put on a white "
    "tablecloth and booked a table."
)


def build_line():
    """Return the single output line, trimmed of stray whitespace."""
    return ENTRY_LINE.strip()


def write_entry():
    """Write the line to the harness output directory."""
    target_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(build_line() + "\n", encoding="utf-8")
    target.chmod(0o644)
    return target


if __name__ == "__main__":
    write_entry()
