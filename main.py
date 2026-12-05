"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
(one line, at most 180 characters) to /output/entry.txt.

Deterministic: the text is a fixed constant. No clock, no randomness,
no network, no input files. Running it twice produces byte-identical
output, whether /output is empty or already holds a stale entry.txt.
"""

import os

ENTRY = (
    "By mid-2027, AI agents buying Bitcoin on every dip push it past "
    "$150,000, and the traders who sold the December crash watch the "
    "machines quietly own the rally they missed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
