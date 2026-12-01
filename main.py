#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single 173-character sales line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output), then verifies it against the bounty gate:
UTF-8 text, 1-199 characters, a single non-blank line.

Pure standard library only.
"""

import os
import sys

LINE = (
    "You don't need this ice \u2014 you're a penguin, you ARE the ice. "
    "But this cube? It makes every other penguin need YOU. "
    "One left, hand-chipped, and it's yours if you waddle fast."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Self-check against the bounty gate: 1-199 chars, single non-blank line.
    with open(path, encoding="utf-8") as f:
        text = f.read()
    stripped = text.strip()
    if not (1 <= len(stripped) <= 199):
        print(f"gate fail: {len(stripped)} chars", file=sys.stderr)
        return 1
    if "\n" in stripped:
        print("gate fail: more than one line", file=sys.stderr)
        return 1
    print(f"wrote {len(stripped)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
