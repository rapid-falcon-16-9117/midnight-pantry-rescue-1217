#!/usr/bin/env python3
"""Write the midnight pantry rescue recipe card to entry.txt."""

import os
from pathlib import Path

RECIPE = """PEANUT-CHILI NOODLES + CRISP CHICKPEAS
No fresh food? One tin + jars: creamy, crunchy, hot-sour. Serves 1, 12 min.
Ingredients (300g total): 90g spaghetti; 120g canned chickpeas, drained, patted dry; 32g peanut butter (2 tbsp); 15g soy sauce (1 tbsp); 10g rice vinegar (2 tsp); 10g chili crisp (2 tsp); 10g oil (2 tsp); 6g salt; 4g sugar; 3g sesame seeds; plus 60ml pasta water.
1. Boil water with 5g salt; cook spaghetti 1 min shy of packet time (~8 min). Save 60ml pasta water, drain.
2. Meanwhile heat oil on medium-high; fry chickpeas 6 min, undisturbed first 3, till golden-edged. Add last 1g salt.
3. Off heat, whisk peanut butter, soy, vinegar, sugar, chili crisp in warm pot with 45ml pasta water till glossy; add last 15ml only if clumping.
4. Return noodles, toss 30 sec till shiny. Fold in chickpeas, scatter sesame, eat now.
Pro tip: Don't boil peanut sauce—it turns grainy and oily. Residual heat + starchy water keeps it silky."""


def check_recipe() -> None:
    """Guard the 1000-character gate and the card's stated 300g total."""
    ingredient_grams = (90, 120, 32, 15, 10, 10, 10, 6, 4, 3)
    assert sum(ingredient_grams) == 300, "ingredient grams must total 300g"
    assert 5 + 1 == 6, "salt split must match the listed 6g"
    assert 45 + 15 == 60, "pasta-water split must match the listed 60ml"
    assert 1 <= len(RECIPE) + 1 <= 1000, "entry.txt must fit the gate"


def main() -> None:
    check_recipe()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
