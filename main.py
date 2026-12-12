#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home-recipe entry text (stdlib only).

The recipe is a two-part build: an amber-wood spine (Part A) carrying the
saffron/jasmine top, amberwood/ambergris heart and fir/cedar/oakmoss base,
plus a separately dissolved sugar-cane accord (Part B) folded in last so the
cotton-candy sweetness does not flatten the woods. Sections are named
constants joined deterministically; a validation pass guards the entry's
length limit and required notes before anything is written.
"""
import os
import sys

TITLE = (
    "BR540 at Home - Two-Part Cotton-Candy Amber "
    "(inspired-by, not the commercial formula)"
)
EQUIPMENT = "0.01g scale; diluted stock from a perfume supplier."
PART_A = (
    "A, amber-wood spine (4.30g): ambroxan 1.50g, amberwood 0.80g, "
    "synthetic ambergris 0.50g, fir balsam 0.40g, jasmine 10% 0.40g, "
    "cedarwood 0.30g, saffron 10% 0.30g, oakmoss 10% 0.10g. "
    "Warm sealed till clear, rest 48h. Saffron+jasmine top, "
    "amberwood+ambergris heart, fir/cedar/oakmoss base."
)
PART_B = (
    "B, sugar-cane accord: ethyl maltol 0.20g dissolved in 2.00g "
    "perfumer's alcohol, folded into A so cotton-candy sweetness "
    "won't flatten woods."
)
FINISH = (
    "FINISH: add 16.00g alcohol (4.50g concentrate + 18.00g alcohol = "
    "22.50g, 20% parfum). Macerate sealed, cool/dark, 3-4 weeks; "
    "shake daily week 1, blotter week 2, skin after week 4. "
    "30ml spray: 2 sprays on pulse points, don't rub. Store cool/dark."
)
SAFETY = (
    "SAFETY: flammable; patch-test inner elbow 24h, stop if irritated; "
    "keep off broken skin/eyes, away from children. "
    "Oakmoss/absolutes can sensitise; not IFRA-certified."
)

SECTIONS = (TITLE, EQUIPMENT, PART_A, PART_B, FINISH, SAFETY)

# Notes named in the bounty brief: saffron + jasmine (top),
# amberwood + ambergris (heart), fir balsam + cedar + sugar cane +
# ambroxan + oakmoss (base). Matched case-insensitively as substrings,
# so e.g. "cedar" is satisfied by "cedarwood".
REQUIRED_NOTES = (
    "saffron",
    "jasmine",
    "amberwood",
    "ambergris",
    "fir balsam",
    "cedar",
    "sugar-cane",
    "ambroxan",
    "oakmoss",
)

MAX_CHARS = 1000


def build_text() -> str:
    """Assemble the entry text from its named sections (no trailing newline)."""
    return "\n".join(SECTIONS)


def validate(text: str) -> None:
    """Fail loudly if the entry breaks its length limit or drops a note."""
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    assert not missing, f"required notes missing: {', '.join(missing)}"
    assert not text.endswith("\n"), "entry must not end with a newline"


def main() -> None:
    text = build_text()
    validate(text)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "wb") as fh:
        fh.write(text.encode("utf-8"))


if __name__ == "__main__":
    main()
