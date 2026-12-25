"""One-line ramen recipe entry.

Writes a single sentence (<=200 chars) to /output/entry.txt.
The line names the broth, tare/seasoning, noodle timing,
toppings, and one memorable trick: miso fried dark first,
Sapporo-style, with butter melted in at the very end.
"""

import os

ENTRY = (
    "Fry 2 tbsp miso in sesame oil till dark, whisk into 400ml simmering "
    "chicken-dashi with ginger; add 90-second fresh noodles, soy-marinated "
    "6½-min egg, scallions, sweet corn, chili crisp, butter last."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        print(text)


if __name__ == "__main__":
    main()
