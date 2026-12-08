"""Houseplant's one-line review entry.

Writes exactly one line -- the review a houseplant would give its
caretaker, in the plant's own voice -- to /output/entry.txt.

Standard library only. No network, no input files, no randomness:
the output is fully deterministic.
"""

import os

LINE = (
    "He owns a watering can shaped like an elephant. "
    "In three years it has never once been filled. "
    "I have named it Tomorrow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
