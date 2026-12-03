#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a one-sentence product-style review of being an adult to
/output/entry.txt: witty, painfully honest, true for almost everyone.
Gate: plain text, a single line, no links/images/line breaks, max 25 words.
"""
import os
import stat

ENTRY = "Adulthood: a premium subscription nobody remembers signing up for \u2014 the perks are bills, back pain, and pretending you know what you're doing."

MAX_WORDS = 25
OUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    # Gate checks: non-empty, single line, <= 25 words, UTF-8 encodable.
    assert text, "entry must not be empty"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    words = text.split()
    assert len(words) <= MAX_WORDS, f"entry has {len(words)} words, max is {MAX_WORDS}"
    data = text.encode("utf-8")
    assert data.decode("utf-8") == text, "entry must round-trip as UTF-8"

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUT_PATH, 0o644)

    # Read back and verify byte-for-byte identical, mode 0644.
    with open(OUT_PATH, "rb") as f:
        back = f.read()
    assert back == data, "read-back mismatch: /output/entry.txt differs from entry"
    mode = stat.S_IMODE(os.stat(OUT_PATH).st_mode)
    assert mode == 0o644, f"mode is {oct(mode)}, expected 0o644"

    print(f"entry written to {OUT_PATH} ({len(words)} words, mode 0644)")
    print(text)


if __name__ == "__main__":
    main()
