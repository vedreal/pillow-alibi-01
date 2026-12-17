#!/usr/bin/env python3
"""Write the pillow's alibi entry to /output/entry.txt."""
import os

# Revised after scoring candidates in NOTES.md: this version names the
# lateness outright ("let you sleep in"), signals the pillow through
# "sobbed into me", and lands its single twist on the final words.
ENTRY = (
    "You sobbed into me all night swearing you'd quit that job, "
    "so I let you sleep in; forgive me for believing you."
)
assert 1 <= len(ENTRY) <= 160


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
