"""One-line laugh-off entry: a smart speaker takes a joke personally."""

import os

LINE = "I told my smart speaker a joke. It paused, updated its firmware, and filed a restraining order."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
