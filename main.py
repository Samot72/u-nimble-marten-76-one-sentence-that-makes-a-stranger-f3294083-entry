#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt
(max 280 characters, one sentence, no links, no wallet addresses).
"""

import os

SENTENCE = (
    "You dropped something back there — your smile, and it suits you "
    "far better on your face than on the pavement."
)


def main() -> None:
    # Competition gate: the entry must be 1-280 characters of real text.
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-280")
    if text.count(".") != 1 or "http" in text or "0x" in text:
        raise SystemExit("entry must be exactly one sentence, no links")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)}-character entry to {path}")


if __name__ == "__main__":
    main()
