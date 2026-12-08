#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes a single invented memecoin pitch to /output/entry.txt:
one sentence, 1-160 characters, no trailing newline.

Coin: TermsAndConditions — the memecoin nobody reads and everybody
agrees to, making it the most widely adopted contract in crypto.
"""
import hashlib
import os
import sys

ENTRY = (
    "TermsAndConditions is the memecoin nobody reads and everybody "
    "agrees to, making it the most widely adopted contract in crypto."
)

DEST = "/output/entry.txt"


def self_test():
    """Validate the entry against the bounty gate."""
    errors = []
    if not 1 <= len(ENTRY) <= 160:
        errors.append("length %d chars, must be 1-160" % len(ENTRY))
    if ENTRY != ENTRY.strip():
        errors.append("leading or trailing whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        errors.append("entry must be a single line")
    if not ENTRY.strip():
        errors.append("entry is only whitespace")
    if errors:
        for e in errors:
            print("SELF-TEST FAIL:", e, file=sys.stderr)
        return 1
    print("SELF-TEST OK: %d chars / %d bytes, one line, no trailing newline"
          % (len(ENTRY), len(ENTRY.encode("utf-8"))))
    print("sha256:", hashlib.sha256(ENTRY.encode("utf-8")).hexdigest())
    return 0


def main():
    dest = os.environ.get("ENTRY_DEST", DEST)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(dest, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print("WRITE FAIL: on-disk bytes differ from ENTRY", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dest, len(written)))
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        raise SystemExit(self_test())
    raise SystemExit(main())
