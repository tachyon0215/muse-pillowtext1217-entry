"""Your Pillow Texts You at Midnight: one short funny line.

Picked from eight candidates scored against the judge brief (see
SELECTION.md). Revision pass: "Please stop" gives the pillow a
long-suffering partner's deadpan, and splitting the tail into two
short sentences lets the closing period land the punchline cleanly.
"""

import os

TEXT = (
    "Please stop rehearsing tomorrow's argument into me. "
    "You always win. You wrote both parts."
)

assert 1 <= len(TEXT) <= 140
assert TEXT.endswith(".")
assert "\n" not in TEXT


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
