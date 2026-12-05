"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
(one line, at most 180 characters) to /output/entry.txt.

Deterministic: the text is a fixed constant. No clock, no randomness,
no network, no input files. Running it twice produces byte-identical
output, whether /output is empty or already holds a stale entry.txt.
"""

import os

ENTRY = (
    "In 2027, the buyers catching every Bitcoin dip are no longer human, "
    "and AI agents bidding around the clock drive Bitcoin to $180,000 "
    "before Christmas while humans sleep."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
