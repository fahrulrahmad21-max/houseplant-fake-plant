"""Write the houseplant's line to /output/entry.txt (gate: 1-160 chars)."""

import os

ACCUSATION = "You watered the fake plant twice this week"
CONTRAST = "and me once last month,"
RESIGNATION = "so I've stopped pretending the windowsill was ever about light."

LINE = " ".join([ACCUSATION, CONTRAST, RESIGNATION])


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
