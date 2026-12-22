"""Funniest One-Line Excuse for Forgetting to Reply."""

import os

# The classic mental-reply failure, blamed on the phone's hurt feelings.
LINE = (
    "Sorry, I replied so thoroughly in my head that my phone, feeling "
    "excluded, refused to pass it on."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
