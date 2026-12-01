"""One Pack, One Seriously Upgraded Bowl.

Writes a complete upgraded instant-noodle recipe for one single pack
to /output/entry.txt: exact amounts for the broth boost, protein,
vegetables, egg and toppings, timed steps with heat levels, two
variations and three tips, in 1-1000 UTF-8 characters.

Python 3, standard library only. Output is fully deterministic.
"""

import os

RECIPE = """MISO-PEANUT BOWL (one pack)

BROTH BOOST: 1 tsp miso, 1 tsp peanut butter, 1 tsp chilli crisp, 1 tsp vinegar, 1/4 tsp sugar. PROTEIN: 80 g chicken thigh (or 100 g tofu). VEG: 60 g cabbage, shredded, 30 g spinach. EGG: 1 large egg. TOPPINGS: 1 spring onion, 1 tsp sesame seeds, 1 lime wedge.

1. Boil 500 ml water on high; add egg, cook 6.5 min, chill, peel, halve.
2. Same pot, high heat: noodles 2 min, stir in the sachet.
3. Add chicken and cabbage; simmer on medium 2 min till done.
4. On low, whisk in miso, peanut butter, vinegar and sugar till smooth; wilt spinach 30 sec.
5. Serve in a bowl; top with egg, spring onion, sesame, chilli crisp; squeeze lime; eat now.

VARIATIONS: 1) Spicy sesame: tahini for peanut butter, plus 1 tsp gochujang. 2) Breakfast bowl: crisp bacon for the chicken, fried egg on top.

TIPS: 1) Pull noodles 30 sec early to keep them firm, not soggy. 2) Acid first: vinegar and lime cut richness before salt. 3) Eat at once, toppings on top; a lid traps steam."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
