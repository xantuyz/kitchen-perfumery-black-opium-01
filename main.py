import os
import sys
from pathlib import Path

RECIPE = """Inspired by Black Opium's public notes, not its original formula: 30.0g batch, 14% strength.
Weigh on a 0.1g scale: pear accord 0.5g, pink pepper oil 0.2g, black coffee absolute 1.0g, jasmine absolute 0.6g, orange blossom absolute 0.5g, vanillin crystals (vanilla) 0.7g, patchouli oil 0.3g, cedarwood oil 0.4g. Fragrance total 4.2g; perfumer's alcohol 25.8g.
1. In a clean glass bottle, add vanillin, coffee absolute and 10.0g alcohol. Stand in warm, not hot, water; swirl until dissolved. No flame: alcohol is flammable.
2. Add patchouli, cedar, jasmine, orange blossom, pear, pink pepper and the remaining alcohol. Cap and shake 1 minute.
3. Label and date it. Macerate cool and dark for 3 weeks, shaking daily in week 1, then rest 1 more week. Coffee-filter any sediment.
Patch test: dab on inner elbow, wait 24-48 hours; do not use if red, itchy or burning. Keep off broken skin and away from eyes.
"""


def choose_output_dir():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


INGREDIENT_GRAMS = (0.5, 0.2, 1.0, 0.6, 0.5, 0.7, 0.3, 0.4)
ALCOHOL_GRAMS = 25.8


def main():
    concentrate = round(sum(INGREDIENT_GRAMS), 1)
    assert concentrate == 4.2
    assert round(concentrate + ALCOHOL_GRAMS, 1) == 30.0
    assert round(concentrate / 30.0 * 100) == 14
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert RECIPE.strip()
    out_dir = choose_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    read_back = target.read_text(encoding="utf-8")
    assert read_back == RECIPE
    assert 1 <= len(read_back) <= 1000


if __name__ == "__main__":
    main()
