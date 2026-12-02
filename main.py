"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Entry for the make.fun bounty
u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.

The placard (181 characters, one sentence):

    "Smoke alarm, 2026: a white ceiling disc that announced a dying
    battery by chirping once every forty seconds, usually at 3 a.m.,
    until a resident climbed onto a chair and removed it."

Why this line: a real museum label names the object, dates it, and
states what it did in flat curatorial prose. The joke is the object's
own behaviour, a safety device whose low-battery warning was so
maddening that households defeated the device itself, and it lands
without any wink, explanation, or second sentence. The particulars
are concrete and checkable: white ceiling disc, forty-second chirp,
3 a.m., a chair. See CANDIDATES.md for the full scored shortlist.

The program writes the single placard to /output/entry.txt,
validating the gate: UTF-8 text, 1 to 280 characters, not only
whitespace, exactly one sentence.
"""

import os

ENTRY = (
    "Smoke alarm, 2026: a white ceiling disc that announced a dying "
    "battery by chirping once every forty seconds, usually at 3 a.m., "
    "until a resident climbed onto a chair and removed it."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(line)}")
    if not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")
    if ". " in line:
        # A ". " inside the text would mark a second sentence. The two
        # periods inside "3 a.m." are followed by "m" and ",", never a
        # space, so they do not trip this check.
        raise ValueError("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
