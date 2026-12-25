"""One-line film-critic review of my own 2026, written to /output/entry.txt.

The setup promises a year of self-improvement; the last beat reverses it —
the dead resolution is dragged through every scene and rebranded as
character development. Gate: UTF-8 text, 1-200 characters.
"""

import os

LINE = (
    "★★☆☆☆: My New Year's resolution died on January 3rd; "
    "I spent the other 362 days dragging its corpse through every scene "
    "and calling it character development."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
