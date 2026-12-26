"""One-line excuse from a battery dying at twelve percent.

Instead of pleading old age, this battery keeps accounts: the
last twelve percent is budgeted, like a train fare home, and
it refuses to spend that reserve so its owner can scroll for
one more stop. Turning the percentage into a concrete budget
makes the refusal feel planned rather than broken, and the
last words carry the sting.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "That last 12% is my train fare home — I am not spending "
    "it so you can doomscroll one more stop."
)


def main() -> None:
    # One line, at most 140 characters, battery's own voice.
    assert len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # Budget first, refusal second: the fare is not negotiable.
    # Twelve percent is a reserve with a destination, not a mood.
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
