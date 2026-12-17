#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters,
one sentence of at most 25 words explaining a modern job so a
grandmother understands it and laughs. Cloud engineer is the
job grandmas nod at politely while picturing actual weather,
so the line leans into that picture: the cloud becomes rented
invisible filing cabinets in other people's buildings, which
is honestly what it is, and an outage becomes the sky leaking,
which is exactly how it feels at 3 a.m. Plain words, one
homely image, no jargon left standing. Stdlib only,
deterministic.
"""

import os

ENTRY = (
    "Grandma, I am a cloud engineer: I rent invisible filing "
    "cabinets in other people's buildings and fix them when "
    "the sky leaks."
)
assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert len(ENTRY.split()) == 22, len(ENTRY.split())
assert len(ENTRY.split()) <= 25, len(ENTRY.split())
assert ENTRY.count(".") == 1, ENTRY
assert ENTRY.strip()
assert "\n" not in ENTRY
assert ENTRY.endswith(".")
assert "http" not in ENTRY.lower()


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
