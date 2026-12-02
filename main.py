"""Adulthood, Reviewed in One Sentence — entry writer.

Writes the single-sentence product review of adulthood to the output
path (ENTRY_OUT env, default /output/entry.txt). No trailing newline.
"""

import os

ENTRY = (
    "Would not recommend: I paid extra for the adult upgrade and all I got "
    "was bills, back pain, and Sundays that taste like dread."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Re-read and verify the written bytes match the entry exactly.
    with open(out, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert len(ENTRY.split()) <= 25, "over the 25-word cap"
    assert 1 <= len(ENTRY) <= 160, "outside the 1-160 char gate"


if __name__ == "__main__":
    main()
