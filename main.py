#!/usr/bin/env python3
"""Write exactly one emoji to /output/entry.txt.

One Emoji for Your Wallet Today (make.fun): the entry is a single
melting-face emoji -- the wallet melting away today. Nothing else:
no words, no letters, no numbers, no newline.
"""

import os
import sys

EMOJI = "\U0001fae0"  # MELTING FACE: the wallet, melting away


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
