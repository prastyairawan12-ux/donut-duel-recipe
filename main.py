#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe — writes the entry to /output/entry.txt."""
import os

RECIPE = "1kg high-protein flour, 11g instant yeast, 120g sugar, 15g salt, 2 eggs, 450ml warm milk (35C), 80g soft butter, 1 tsp vanilla. Mix flour, yeast, sugar; add milk, eggs, vanilla; knead 8 min. Add butter and salt; knead 7 min until smooth and elastic. Rest 10 min so the strong flour relaxes. Proof 60 min until doubled. Roll 1.5cm thick, cut 8cm rings, rest 30 min until puffy. Fry at 170-175C, 60-90 sec per side, until crisp and golden. Drain on paper 2 min, glaze while warm for soft, pillowy donuts. Toppings: (1) sugar glaze: 200g icing sugar + 3 tbsp milk + vanilla. (2) chocolate glaze: 150g dark chocolate + 50ml cream, add sprinkles. Tips: keep oil at 170-175C with a thermometer, too hot burns, too cool soaks oil; fry when puffy but still springy, never over-proof or they collapse; do not crowd the pan, fry 3-4 at a time."

# The bounty gate: /output/entry.txt must be UTF-8, 1-1000 characters.
MIN_LEN = 1
MAX_LEN = 1000

def main():
    if not MIN_LEN <= len(RECIPE) <= MAX_LEN:
        raise ValueError(
            f"recipe is {len(RECIPE)} characters, must be {MIN_LEN}-{MAX_LEN}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Verify what was written is exactly the recipe, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != RECIPE:
        raise ValueError("written entry.txt does not match the recipe")
    print(RECIPE)

if __name__ == "__main__":
    main()
