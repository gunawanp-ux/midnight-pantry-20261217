"""Midnight Pantry Rescue recipe card (600-950 chars, cap 1000)."""
import os

ENTRY = """Midnight Garlic-Chili Butter Noodles (serves 1, 9 minutes)
Pantry: 80g spaghetti or instant noodles, 1 egg, 20g butter, 2 garlic cloves sliced, 1 tsp soy sauce, 1 tsp chili flakes, 1 tsp sugar, 60ml noodle water, black pepper, 50g frozen peas (optional).
The ratio that saves you: 1 tsp soy : 1 tsp sugar : 60ml starchy water = glossy sauce, never soup.
1) Boil noodles in well-salted water; add peas for the last 60 seconds. Reserve 60ml water, then drain.
2) Melt butter on low and fry garlic 45 seconds until pale gold, not brown. Off the heat, stir in chili, soy and sugar.
3) Toss noodles in the pan with half the water for 30 seconds; add the rest only if it looks dry.
4) Push noodles aside, scramble the egg in the empty corner, fold it through, pepper heavily, eat from the pan.
Pro tip: crack the egg into the hot drained noodles off-heat instead for a silky, carbonara-style coating \u2014 residual heat cooks it, no cream, no extra pan."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
