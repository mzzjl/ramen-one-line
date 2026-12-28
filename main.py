"""Write the one-line ramen recipe to /output/entry.txt.

The line was picked from 25 drafted candidates scored against the
judging criteria in order: a complete recipe naming broth, noodles,
seasoning and toppings; cookable tonight with concrete amounts and
timing; one memorable trick.  The tare is whisked in the bowl (tahini,
soy, chili oil, garlic), hot chicken stock is ladled over it, and the
trick is pouring the soy-crisped pork's own fat over everything last.
An earlier, longer draft ran over the 200-character gate and was
compressed to 198 characters without dropping the amounts.
"""

import os

LINE = (
    "Whisk 1 tbsp each tahini and soy with chili oil and garlic in the "
    "bowl, ladle over 400ml hot chicken stock, add 2-minute noodles, "
    "soy-crisped pork, bok choy and peanuts, then pour its fat over last."
)


def main():
    # The gate: UTF-8 text of 1 to 200 characters on one line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
