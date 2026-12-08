#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.
The line targets three failure modes the judge brief names explicitly:
a hallucinated API (checked against the real library), a broken
verification loop (tests run before claiming done), and silent
unconfirmed work (anything unverified is listed, not hidden).

Stdlib only. Deterministic: same input, same bytes, every run.
"""

import hashlib
import os
import sys

ENTRY = (
    "Before claiming done, run the tests, grep the real library "
    "for every API you called, and list anything you could not verify."
)

# Pinned digest of ENTRY. main() refuses to write if the constant ever
# drifts from this pin, so a typo or an accidental edit can never ship
# a different sentence silently. Recompute with:
#   python3 -c "import hashlib; print(hashlib.sha256(ENTRY.encode()).hexdigest())"
ENTRY_SHA256 = "a7ec1014d697b1a4d1a25b5300f153c897f844c0d05339b816e2465e5ef47bc3"

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        print(f"entry must be 1-200 chars, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        print("ENTRY drifted from its pinned sha256; refusing to write",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read back what landed on disk: the file the judge grades must be
    # byte for byte the pinned sentence, not just what we intended to write.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("read-back mismatch on /output/entry.txt", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
