"""What the Elevator Would Say entry: write one funny line to /output/entry.txt."""

import os

SETUP = "Weight limit 1,000 kilos."
TURN = "I have carried your secrets, your groceries, and your lies about the gym."


def build_line():
    return SETUP + " " + TURN


LINE = build_line()


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
