#!/usr/bin/env python3
"""Print a concise DIY fragrance formula inspired by Santal 33."""

import argparse
from pathlib import Path

TEXT = """Inspired-by Santal 33 - 10.00g concentrate (not original; all amounts g)
Top (0.75g): cardamom oil 0.50; bergamot FCF 0.25
Heart (2.30g): iris/orris accord 0.90; violet accord 0.50; papyrus (cypriol) oil 0.50; leather accord 0.40
Base (6.95g): Australian sandalwood oil/accord 3.85; Virginia cedarwood 1.15; Iso E Super 0.75; amber accord 0.20; white musk accord 0.35; ambroxan 0.65
Dilute: 10g concentrate + 40g perfumer's alcohol = 50g at 20% w/w.
Method: Use undiluted cosmetic-grade materials, a 0.01g scale, gloves, and ventilation. Stir ambroxan into the alcohol in amber glass until dissolved; add base, heart, then top. Macerate capped 3-4 weeks cool and dark, shaking every few days; rest 1 week. If cloudy, chill 24h and decant.
Balance: Creamy sandalwood leads; cedar/papyrus stay dry, iris/violet powdery, leather an accent, ambrox/musk musky on skin, cardamom a spiced lift.
Safety: Never apply concentrate undiluted. Patch-test the finished dilution on the inner elbow for 24-48h; stop if irritation occurs. Avoid eyes and broken/irritated skin. Flammable; keep from children, heat, and flame. Follow suppliers' IFRA/usage limits; accords vary in strength."""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="/output/entry.txt")
    args = parser.parse_args()

    assert TEXT.isascii(), "TEXT must be ASCII only"
    assert len(TEXT) <= 1200, f"TEXT is {len(TEXT)} chars, limit is 1200"

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="ascii")
    print(TEXT)


if __name__ == "__main__":
    main()
