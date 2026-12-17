#!/usr/bin/env python3
"""Write the 3-Minute Barista Cold Brew Concentrate Formula entry text.

A 1:6 concentrate (100g coffee to 600g water), fridge-steeped 16 hours
and diluted 1:2. The anti-bitterness secret is straining through rinsed
paper without ever squeezing the grounds, which keeps harsh, muddy
extraction out of the cup.
"""

from pathlib import Path

TEXT = (
    "100g coarse coffee (breadcrumbs)+600g cold filtered water (1:6) "
    "in jar; stir until no dry pockets, cover, fridge 16h. Strain via "
    "rinsed paper, never squeeze. Dilute 1:2 over ice."
)


def main() -> None:
    # Guard the 180-character cap the bounty enforces on the recipe.
    assert 1 <= len(TEXT) <= 180, f"recipe is {len(TEXT)} characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
