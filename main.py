"""Write the iced matcha latte recipe entry to /output/entry.txt."""

import os

RECIPE_LINES = [
    "Iced matcha latte, one glass: 4 g ceremonial matcha, 60 g water at 80 C,",
    "10 g honey or sugar, 160 g cold milk, 120 g ice.",
    "Sift the matcha into a bowl, add the water, and whisk in a fast W motion",
    "for 20 seconds until no clumps remain and a fine foam forms. Stir in the",
    "sweetener while it is warm. Fill a glass with the ice, pour in the milk,",
    "then float the matcha slowly over the back of a spoon so it layers green",
    "on white. Tip: keep the water at 80 C, never boiling; hotter water turns",
    "ceremonial matcha bitter, and 4 g to 160 g milk keeps it vivid, never milky.",
]


def build_entry() -> str:
    return "\n".join(RECIPE_LINES) + "\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
