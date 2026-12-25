"""One-line ramen recipe entry for make.fun.

The trick: fry the miso in sesame oil until dark before whisking it
into the broth, so the tare tastes toasted and smoky, not raw.
"""

import os

ENTRY = (
    "Simmer 800ml chicken stock with ginger, garlic, shiitake 20 min; "
    "fry 2 tbsp miso in sesame oil till dark, whisk in with soy; "
    "boil ramen noodles 2 min; top with 6-min egg, scallions, corn, chili oil."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
