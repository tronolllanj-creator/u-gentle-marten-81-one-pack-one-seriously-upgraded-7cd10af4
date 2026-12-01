#!/usr/bin/env python3
"""Write the winning upgraded instant-noodle recipe to /output/entry.txt.

The recipe text is embedded verbatim; the program only writes it out.
The recipe upgrades exactly one pack of instant noodles.
"""
import os

RECIPE = 'Thai Coconut Curry Noodles. Upgrades 1 pack instant noodles. Broth: 120ml full-fat coconut milk, 1 tbsp red curry paste, 1 tbsp fish sauce, 1 tsp brown sugar. Protein: 80g shrimp. Veggies: 50g shiitake, 40g spinach. Egg: 1 ajitsuke egg, halved. Toppings: 2 sprigs cilantro, 1 lime wedge. Heat 350ml water to rolling boil (high). Stir in paste and coconut milk. Add shrimp, mushrooms, and the noodles from the pack; boil vigorously 2 min. Add spinach, fish sauce, sugar; drop heat to medium. Cook 1 min until shrimp pink. Ladle soup into bowl. Top with egg and cilantro. Squeeze lime before eating. Variations: Use crumbled fried tofu; add chili oil drizzle. Tips: 1. Use full-fat coconut for rich texture coating noodles. 2. Add spinach last to prevent soggy sludge. 3. Boil shrimp only until pink for tender, not rubbery, texture.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
