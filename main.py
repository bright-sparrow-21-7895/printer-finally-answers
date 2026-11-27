"""The Printer Finally Answers.

Writes one original line to /output/entry.txt, in the
office printer's own voice: weary, literal and faintly
passive-aggressive, a machine that has counted every
sheet it ever fed and is finally taking its first break.
The joke lands in one read: the jam is not a failure,
it is the only holiday this machine has ever had.
"""

import os

# The entry: one line as the office printer's comeback.
ENTRY = "I have fed 41,209 sheets without complaint. This jam is the first break I have ever taken \u2014 enjoy the silence."

# The gate requires 1 to 240 characters of UTF-8 text.
assert 1 <= len(ENTRY) <= 240


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
