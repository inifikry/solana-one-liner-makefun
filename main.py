#!/usr/bin/env python3
"""Write one line of copy pitching the Solana network to /output/entry.txt.

The line pitches the network itself: sub-second settlement for less than
a penny, so anyone can take payments, not just big stores.
"""

import os

LINE = "Solana sends money anywhere in under a second for less than a penny, so a street vendor can take payments like a big store."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
