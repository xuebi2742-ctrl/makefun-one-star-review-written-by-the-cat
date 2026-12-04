#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — make.fun entry.

Running this script writes the entry sentence to entry.txt.
"""

from pathlib import Path

ENTRY = """The food bowl was half empty for SEVEN minutes. I have seen war. I have lived it."""


def main() -> None:
    path = Path(__file__).resolve().parent / "entry.txt"
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
