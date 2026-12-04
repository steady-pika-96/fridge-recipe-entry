"""Write the selected breakfast recipe to the competition's output file."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 1000

ENTRY = """Sunrise Scramble on Crispy Toast (10 min; 1 serving)

Ingredients: 1 tsp oil; 2 slices wholemeal bread; 50 g frozen chopped spinach; 3 large eggs; 100 g cottage cheese; 1/4 tsp smoked paprika; 1/8 tsp salt; 1/4 tsp black pepper.

1. Heat the oil in a non-stick frying pan over medium heat. Toast the bread for 1-2 min per side until golden and crisp; put on a plate.
2. Add the spinach and stir for 2 min until hot and dry. Meanwhile, whisk the eggs, cottage cheese, paprika, salt and pepper in a bowl.
3. Lower the heat to medium-low. Pour in the egg mixture and stir gently for 2-3 min, scraping the pan, until just set and creamy; remove from the heat before it dries.
4. Spoon the scramble over the toast and serve hot.

Protein: about 39 g per serving (varies with bread and cottage cheese)."""


def main() -> None:
    """Validate the entry against the text gate, then write it unchanged."""
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= MAX_CHARACTERS:
        raise ValueError("Entry must be 1-1000 characters and not whitespace-only")
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
