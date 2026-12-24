import os

ENTRY = "Lag."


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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
