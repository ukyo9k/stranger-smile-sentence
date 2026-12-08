#!/usr/bin/env python3
"""Write one original sentence to /output/entry.txt.

Entry for make.fun bounty "One sentence that makes a stranger smile"
(u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083).

Pure standard library, deterministic, no network.
"""

import os

SENTENCE = (
    "You look like someone who still waves at dogs, and honestly, "
    "the world could use a lot more of that energy today."
)


def main() -> None:
    text = SENTENCE
    assert 1 <= len(text) <= 280, "sentence must be 1-280 characters"
    assert text.strip() == text, "no surrounding whitespace"
    assert text.count(".") == 1 and text.endswith("."), "exactly one sentence"
    assert "http" not in text and "0x" not in text, "no links or wallet addresses"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    with open(path, "rb") as f:
        data = f.read()
    assert data == text.encode("utf-8"), "written bytes do not match sentence"
    assert not data.endswith(b"\n"), "no trailing newline"
    print(f"Wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
