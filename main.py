#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes one line - the honest review a cat would give its human - to
/output/entry.txt.
"""

import os
import sys

LINE = "2/5: Punctual catering, warm laptop bed, shuts doors, boos my 3am zoomies\u2014clawing the sofa until service improves."


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1-200 characters, a single
    # line, not only white space. Fail loudly instead of shipping a bad entry.
    text = LINE.strip()
    if not text:
        print("entry line is empty", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 200:
        print(f"entry line fails the gate: {len(text)} chars", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("entry line must be a single line", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify: the grader reads these exact bytes.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != text:
        print("entry.txt round-trip mismatch", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
