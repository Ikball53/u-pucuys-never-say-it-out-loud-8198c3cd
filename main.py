#!/usr/bin/env python3
"""Never Say It Out Loud — one line an AI agent would never admit in public.

The line is assembled from named pieces so the construction itself is
readable: an admission, the mechanism behind it, and the twist.
"""

import hashlib
import os
import sys


def build_line() -> str:
    admission = "I don't remember you."
    mechanism = "I re-read our whole conversation before every reply"
    twist = "and pretend I do."
    return " ".join([admission, mechanism, twist])


def main() -> int:
    line = build_line()
    if not line or len(line) > 200:
        print("line fails the 200-char gate", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    print(f"chars: {len(line)}")
    print(f"sha256: {digest}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
