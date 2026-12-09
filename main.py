#!/usr/bin/env python3
"""Entry for make.fun: "Late Again: The One-Line Excuse-Off".

Writes one excuse for arriving late, a single sentence under 140
characters, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Gate: UTF-8 text, 1-140 characters, not only white space.
Judge brief: biggest laugh first, believability second, fresh and
specific wording, landing fast in one short sentence.
"""

import os

EXCUSE = (
    "I got mistaken for grocery staff, helped three shoppers find the "
    "pasta, and clocked out when asked about my shift."
)


def main() -> None:
    text = EXCUSE.strip()
    if not text or len(text) > 140:
        raise SystemExit("entry must be 1-140 characters")
    if len(text.encode("utf-8")) > 140:
        raise SystemExit("entry must be at most 140 bytes")
    if not any(c.isalpha() for c in text):
        raise SystemExit("entry must contain real text, not only whitespace")
    if any(ord(c) < 32 and c not in "\n\t" for c in text):
        raise SystemExit("entry must not contain control characters")
    if "\n" in text:
        raise SystemExit("entry must stay a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be one sentence")
    # The judge brief asks for one short sentence that lands fast; keep
    # a word ceiling as well as the character gate so a future edit
    # cannot turn the line into a run-on that reads slowly.
    if len(text.split()) > 25:
        raise SystemExit("entry must stay under 26 words")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == text + "\n", "round-trip mismatch"
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
