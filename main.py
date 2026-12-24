"""Write the router's one-line excuse to /output/entry.txt."""

import os

EXCUSE = "Lag."


def main() -> None:
    assert "\n" not in EXCUSE and len(EXCUSE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
