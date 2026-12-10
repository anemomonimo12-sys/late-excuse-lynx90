"""Entry for 'Funniest One-Line Excuse for Being Late'.

Writes the one-line excuse to /output/entry.txt, as the harness expects.
The output directory is created if it does not exist yet, and the file
contains exactly the excuse line with no trailing newline.
"""

from pathlib import Path

EXCUSE = "Sorry I'm late. I sat down for just one second and the couch filed for custody."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

MAX_CHARS = 200


def validate(excuse: str) -> str:
    """Enforce the competition rules: one line, at most 200 characters.

    Raises ValueError if the excuse breaks either rule, so a bad edit
    fails loudly here instead of silently producing an invalid entry.
    """
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be a single line")
    if not excuse.strip():
        raise ValueError("excuse must not be empty")
    if len(excuse) > MAX_CHARS:
        raise ValueError(f"excuse is {len(excuse)} chars, limit is {MAX_CHARS}")
    return excuse


def write_entry() -> Path:
    """Write the excuse to the entry file and return its path."""
    validate(EXCUSE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(EXCUSE, encoding="utf-8")
    return OUTPUT_FILE


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
