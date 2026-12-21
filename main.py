"""Writes one funny line: a cat's excuse for knocking it over."""

import os

LINE = (
    "I swatted the chess queen off the board because she moved in every "
    "direction like she owned the place, and that position is filled."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, one line.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
