"""Write one funny line about typing dots that stop."""

import os

LINE = (
    "My brother's typing dots stopped, so before he could ask, "
    "I confessed the new dent in his passenger door was mine."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
