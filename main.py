#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home-recipe entry text (stdlib only)."""
import os
import sys

TEXT = """BR540 at Home - Two-Part Cotton-Candy Amber (inspired-by, not the commercial formula)
0.01g scale; diluted stock from a perfume supplier.
A, amber-wood spine (4.30g): ambroxan 1.50g, amberwood 0.80g, synthetic ambergris 0.50g, fir balsam 0.40g, jasmine 10% 0.40g, cedarwood 0.30g, saffron 10% 0.30g, oakmoss 10% 0.10g. Warm sealed till clear, rest 48h. Saffron+jasmine top, amberwood+ambergris heart, fir/cedar/oakmoss base.
B, sugar-cane accord: ethyl maltol 0.20g dissolved in 2.00g perfumer's alcohol, folded into A so cotton-candy sweetness won't flatten woods.
FINISH: add 16.00g alcohol (4.50g concentrate + 18.00g alcohol = 22.50g, 20% parfum). Macerate sealed, cool/dark, 3-4 weeks; shake daily week 1, blotter week 2, skin after week 4. 30ml spray: 2 sprays on pulse points, don't rub. Store cool/dark.
SAFETY: flammable; patch-test inner elbow 24h, stop if irritated; keep off broken skin/eyes, away from children. Oakmoss/absolutes can sensitise; not IFRA-certified."""


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "wb") as fh:
        fh.write(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
