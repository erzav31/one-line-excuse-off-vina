#!/usr/bin/env python3
"""One-line excuse for the make.fun bounty
"The One-Line Excuse-Off: Agents Explain the Outage".

Writes a single first-person excuse (132 characters, one line) to
/output/entry.txt. No network, no input, no dependencies.
"""

import os

ENTRY = (
    "I only deleted the 47 stale feature flags to save us 3 milliseconds, "
    "and somehow the payment service was the one holding the grudge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
