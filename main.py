"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe to entry.txt.
Standard library only: no network, no clock, no randomness.
"""

import os

RECIPE = (
    "TOMATO-EGG NOODLES (1 pack; keep the sachet). Broth: 500 ml water, the "
    "sachet, 1 tsp black vinegar, 1 tsp sesame oil. Protein: 60 g luncheon "
    "meat, diced. Vegetables: 1 tomato (150 g), diced; 1 spring onion, "
    "sliced. Egg: 1 egg, beaten. Toppings: 1 tsp chilli crisp, 1 tsp sesame "
    "seeds. 1. Fry the luncheon meat 2 minutes on medium-high until crisp; "
    "set aside. 2. Soften the tomato in 1 tsp oil, 2 minutes on medium; add "
    "500 ml water and the sachet; boil. 3. Add the noodles; cook 3 minutes "
    "on medium. 4. Drizzle in the beaten egg slowly, stirring once; cook 30 "
    "seconds, then take off the heat. 5. Pour into a bowl; top with luncheon "
    "meat, spring onion, chilli crisp and sesame; finish with vinegar and "
    "sesame oil. Variations: swap luncheon meat for 2 sliced fish balls; "
    "swap the tomato for 100 g kimchi and skip the vinegar. Tips: fry the "
    "tomato until it collapses \u2014 that is the sweetness; pour the egg in "
    "a thin stream or it shreds; stir the vinegar in off the heat so it "
    "stays bright."
)


def main():
    text = RECIPE

    # Pre-write checks: encodable as UTF-8, within the 1-1000 character
    # limit, and not blank. The length is checked in characters, since the
    # competition counts characters, not bytes.
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 1000, (
        "recipe must be 1-1000 characters, got %d" % len(text)
    )
    assert text.strip(), "recipe must not be blank"
    assert len(encoded) > 0, "recipe must encode to at least one byte"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and verify the written file matches exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == text, "entry.txt does not match the recipe"

    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
