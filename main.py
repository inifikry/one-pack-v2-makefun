"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded instant-noodle recipe for a single pack
to /output/entry.txt. The recipe has exact amounts for the broth boost,
protein, vegetables, egg and toppings, timed cooking steps with heat
levels, two variation ideas and three tips, in 1-1000 UTF-8 characters.

Python 3 standard library only. Output is fully deterministic.
"""

import os

RECIPE = """MISO-PEANUT BOWL (1 pack)

BROTH: 1 tsp miso, 1 tsp peanut butter, 1 tsp chilli crisp, 1 tsp vinegar, 1/4 tsp sugar. PROTEIN: 80 g chicken thigh (or 100 g tofu). VEG: 60 g cabbage, shredded, 30 g spinach. EGG: 1 large egg. TOPPINGS: 1 spring onion, 1 tsp sesame seeds, 1 lime wedge.

1. Boil 500 ml water on high. Add egg; cook 6.5 min, cool, peel, halve.
2. Same water, high heat: cook noodles 2 min, stir in seasoning sachet.
3. Add chicken and cabbage; simmer on medium 2 min until done.
4. Low heat: stir in miso, peanut butter, vinegar, sugar until smooth; add spinach 30 sec.
5. Bowl it up. Top with egg, spring onion, sesame, chilli crisp; squeeze lime over; eat at once.

VARIATIONS: 1) Spicy sesame: tahini plus 1 tsp gochujang. 2) Breakfast bowl: crisp bacon for the chicken, fried egg on top.

TIPS: 1) Undercook noodles 30 sec so they stay firm, not soggy. 2) Acid before salt: vinegar and lime cut the richness. 3) Serve at once, toppings on top; a lid traps steam."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
