#!/usr/bin/env python3
"""One Packet, One Genius Upgrade \u2014 make.fun entry.

Writes a single line to /output/entry.txt.
"""

import os

LINE = ('One soft egg, dropped in at the last minute, plus a spoonful of chilli crisp: the packet stays instant, the bowl tastes like it studied abroad.')


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
