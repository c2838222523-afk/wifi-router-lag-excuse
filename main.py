"""Write the router's one-line excuse to /output/entry.txt.

The router dropped the call. Asked why, it had exactly one word.
"""

from pathlib import Path

EXCUSE = "Lag."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def validate(excuse: str) -> str:
    """The entry must be a single line of at most 160 characters."""
    assert excuse, "excuse must not be empty"
    assert "\n" not in excuse and "\r" not in excuse, "excuse must be one line"
    assert len(excuse) <= MAX_CHARS, f"excuse exceeds {MAX_CHARS} characters"
    return excuse


def main() -> None:
    excuse = validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse + "\n", encoding="utf-8")
    print(excuse)


if __name__ == "__main__":
    main()
