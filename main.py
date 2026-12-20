"""Write the houseplant's line to /output/entry.txt (gate: 1-160 chars)."""

import os

ACCUSATION = "You watered the fake plant twice this week"
CONTRAST = "and me once last month,"
RESIGNATION = "so I've stopped pretending the windowsill was ever about light."

LINE = " ".join([ACCUSATION, CONTRAST, RESIGNATION])


def validate(line: str) -> str:
    """Return the plant's line unchanged once it clears the one-line gate."""
    if "\n" in line:
        raise ValueError("the plant speaks in one line only")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, gate is 1-160")
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
