"""Taste of Home: One Line, One Trick.

Writes a single home recipe line to /output/entry.txt: a named dish
and the one trick that makes it taste like home. The trick is eggs
fried hard in smoking scallion oil so their edges lace and crisp
before the jammy tomato broth softens them again.
"""

import os

LINE = (
    "Grandma's tomato-egg noodles taste like home: eggs fried in "
    "smoking scallion oil till the edges lace and crisp, then drowned "
    "in jammy tomato broth — we slurp first, pretending we weren't hovering."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
