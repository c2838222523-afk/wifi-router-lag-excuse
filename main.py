"""Wi-Fi router excuse entry for make.fun.

The router excuse is a single line, at most 160 characters, written to
/output/entry.txt. The excuse itself is exactly: Lag.
"""

from pathlib import Path

ENTRY = "Lag."
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> str:
    """Ensure the excuse is a single line of at most 160 characters."""
    entry = entry.strip()
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 160:
        raise ValueError("entry must be at most 160 characters")
    return entry


def main():
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
