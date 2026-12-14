"""Write the locked one-line alarm clock excuse to /output/entry.txt."""

import os

ENTRY = (
    "My minute hand reached 7, saw you drooling on the pillow, "
    "and quietly walked back to 6:59."
)


def main() -> None:
    # Deterministic: the same bytes on every run, no network, no input.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
