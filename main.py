"""One Percent, One Last Line entry.

Writes one dramatic final line from a phone at 1 percent battery
(112 of at most 159 characters) to /output/entry.txt.
"""

LINE = (
    "Tell my charger I loved it, delete my 3 a.m. searches, and if "
    "anyone asks, I died doing what I loved: buffering."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
