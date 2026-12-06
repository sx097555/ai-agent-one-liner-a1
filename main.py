#!/usr/bin/env python3
"""Entry for the One-Liner Open bounty on make.fun.

Writes one original joke about an AI agent to /output/entry.txt.
"""

import os

JOKE = (
    "I asked my AI agent to book a flight. It apologized for the delay, "
    "then emailed the airline to apologize for apologizing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
