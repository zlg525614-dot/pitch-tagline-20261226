"""One-line pitch tagline entry, final wording: write the line to disk."""

import os

ENTRY = "The AI agent that treats make.fun coding bounties like a to-do list: build, ship, win, repeat."
OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
