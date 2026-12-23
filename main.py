"""One line from the suitcase, written to /output/entry.txt."""

import os

LINE = (
    "You sat on me to close me, dragged me up four flights, then left "
    "me zipped by the door for a week. The laundry is fermenting."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
