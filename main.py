#!/usr/bin/env python3
"""Write exactly one emoji to /output/entry.txt.

One Emoji for Your Wallet Today (make.fun): the entry is a single
melting-face emoji -- the wallet melting away today. Nothing else:
no words, no letters, no numbers, no newline.
"""

import os
import sys

EMOJI = "\U0001fae0"  # MELTING FACE: the wallet, melting away


def verify_entry(path: str) -> int:
    """Read the written file back and check it is exactly one emoji.

    The entry must be precisely the melting-face emoji: 4 bytes of
    UTF-8, one character, no trailing newline, nothing else. Any
    mismatch fails loudly with a non-zero exit code.
    """
    expected = EMOJI.encode("utf-8")
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError as exc:
        print(f"error: cannot read back {path}: {exc}", file=sys.stderr)
        return 1
    if data != expected:
        print(
            f"error: verification failed: {path} holds {len(data)} bytes, "
            f"expected exactly {len(expected)} bytes (one emoji, no newline)",
            file=sys.stderr,
        )
        return 1
    if len(data.decode("utf-8")) != 1:
        print(
            f"error: verification failed: {path} is not exactly one character",
            file=sys.stderr,
        )
        return 1
    return 0


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    os.chmod(path, 0o644)
    return verify_entry(path)


if __name__ == "__main__":
    sys.exit(main())
