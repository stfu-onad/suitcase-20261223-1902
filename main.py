"""Write the suitcase's one line to /output/entry.txt.

The contest asks for a single line, at most 160 characters, spoken
by a suitcase right after the trip ends.
"""

import os

# Each clause adds a fresh indignity — sat on, dragged upstairs,
# abandoned zipped by the door — before the laundry delivers the punchline.
LINE = (
    "You sat on me to close me, dragged me up four flights, then left "
    "me zipped by the door for a week. The laundry is fermenting."
)


def output_path() -> str:
    """Return the entry path, preferring /output when writable."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output/entry.txt"


def main() -> None:
    """Write the line with a trailing newline and echo it."""
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
