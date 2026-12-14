"""The Honest Excuse entry.

Writes one line to /output/entry.txt: the excuse given to a boss for
missing a deadline, honest enough that it might actually work.
"""

import os

LINE = (
    "I actually finished it on Tuesday, then spent three days "
    "afraid to open it in case I hadn't."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
