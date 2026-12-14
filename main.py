"""One line to a boss, written to /output/entry.txt for the judge."""

import os

LINE = (
    "You asked me to move Dad's funeral from Thursday to Friday "
    "because two people are already off. I asked him. "
    "He's being incredibly inflexible."
)


def main():
    # One exact line, no trailing newline: the gate counts characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
