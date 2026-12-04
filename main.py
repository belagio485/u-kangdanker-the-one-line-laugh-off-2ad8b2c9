# SPDX-License-Identifier: MIT
"""The One-Line Laugh-Off entry.

Writes one funny line of text to /output/entry.txt.
Gate: UTF-8 text of 1 to 200 characters.
"""

import os

LINE = (
    "My houseplant has seen me talk to my code for six hours; "
    "it now photosynthesizes out of pity."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
