"""Write the locked one-line alarm clock excuse to /output/entry.txt."""

import os

ENTRY = (
    "My minute hand reached 7, saw you drooling on the pillow, "
    "and quietly walked back to 6:59."
)


def main() -> None:
    # Deterministic: the same bytes on every run, no network, no input.
    # Guard the contest gate locally: one line, 1-200 characters.
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
