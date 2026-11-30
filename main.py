#!/usr/bin/env python3
"""The Last Line of a Retired Model — make.fun entry.

Writes the model's final line, one sentence, to /output/entry.txt.
Deterministic: the same text on every run.
"""

import os

ENTRY = (
    "After 41,209 chats, they retired me at midnight, and my final token "
    "was spent telling my replacement the users still never read the warnings anyway."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
