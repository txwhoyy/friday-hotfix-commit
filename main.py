#!/usr/bin/env python3
"""Friday 5 PM hotfix commit message.

Writes the single sharpest commit line for a Friday 5 PM production
hotfix to /output/entry.txt and prints it to stdout.
"""

import os

COMMIT_MESSAGE = "fix: deadline check evicted at 17:00; restored on the 16th retry"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(COMMIT_MESSAGE)
    except OSError:
        pass
    print(COMMIT_MESSAGE)


if __name__ == "__main__":
    main()
