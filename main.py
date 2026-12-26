"""One Line From Your Suitcase After the Trip.

The program writes a single line, spoken by the suitcase right after
the trip, to /output/entry.txt (UTF-8, one line, 1-160 characters).
"""

import os

LINE = (
    "You sat on me to close me, fed me a snow globe, then left me by "
    "the door for a week \u2014 I still smell like airport carpet."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
