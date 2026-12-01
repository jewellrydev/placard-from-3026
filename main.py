"""Placard from 3026: a museum wall card explaining a 2026 household object.

Writes one single-sentence placard to /output/entry.txt (and prints it).
Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
"""

import os

ENTRY = (
    "Remote control, 2026: a plastic wand of forty-one buttons, of which a "
    "household used four, that commanded the television from the sofa by "
    "invisible light, so its owners never once had to stand."
)

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)}/{MAX_CHARS} chars]")


if __name__ == "__main__":
    main()
