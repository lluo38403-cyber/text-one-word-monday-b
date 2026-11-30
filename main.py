"""One Word for Monday: the whole week in a single word."""

import os


def main():
    os.makedirs("/output", exist_ok=True)
    # the shortest honest review of Monday there is
    word = "Nope"
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(word + "\n")


if __name__ == "__main__":
    main()
