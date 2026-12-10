"""Entry for 'Funniest One-Line Excuse for Being Late'.

Writes the one-line excuse to /output/entry.txt, as the harness expects.
"""

import os

LINE = "Sorry I'm late. I sat down for just one second and the couch filed for custody."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
