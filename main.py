#!/usr/bin/env python3
"""Print one funny, believable excuse for being late."""

import os

LINE = "Sorry I'm late — my GPS said 'recalculating' so often, I think we're now in couples therapy."


def main() -> None:
    print(LINE)
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            break
        except OSError:
            continue


if __name__ == "__main__":
    main()
