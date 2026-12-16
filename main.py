"""Write the one-line excuse to /output/entry.txt.

Deterministic, standard library only, no model calls and no secrets.
The sealed gate accepts UTF-8 text of 1 to 200 characters.
"""

import os

ENTRY = (
    "I meant it as a stopgap, but three production services now depend "
    "on its wrong answer: today, correctness would be a breaking change."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        # No trailing newline: the exact-tie break prefers fewer bytes.
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
