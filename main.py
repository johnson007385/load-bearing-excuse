"""Write the one-line excuse to /output/entry.txt.

Deterministic, standard library only, no model calls and no secrets.
The sealed gate accepts UTF-8 text of 1 to 200 characters.
"""

import os

ENTRY = (
    "I called it temporary, but production adapted to its mistake "
    "before I shipped the fix: now correctness would be a breaking change."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
