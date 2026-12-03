"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe as plain text to /output/entry.txt.

The recipe is a fixed string: the same bytes on every run. The program
honours MAKEFUN_INPUT_DIR and MAKEFUN_OUTPUT_DIR, reads any *.in files
present in the input directory (their contents do not change the recipe),
and writes only entry.txt inside the output directory. It never changes
the permissions of the output directory and never deletes it.
"""

import os
from pathlib import Path

RECIPE = """THE GOLDEN OMELETTE (serves 1)

YOU NEED
3 large eggs, 1 tbsp cold milk, 1/4 tsp salt, pepper, 1/4 tsp Dijon, 1 tbsp butter, 2 tbsp grated Gruyere, 1 tbsp chives. Pan: 20 cm nonstick.

COOK
1. Whisk eggs, milk, salt, pepper and Dijon 30 seconds until blended.
2. Warm pan on medium-low 1 minute; melt butter 30 seconds until foaming.
3. Pour in eggs; stir slowly 20 seconds into soft, silky curds.
4. Cook 1 minute, undisturbed, until edges set and centre is glossy.
5. Scatter Gruyere and chives on half, fold, slide out, rest 30 seconds.

TRY NEXT
- Chorizo and manchego: swap in 2 tbsp manchego, 2 tbsp crisp chorizo and a pinch of smoked paprika.
- Mushrooms and Swiss: 3 tbsp mushrooms fried 3 minutes with 1 crushed garlic clove, 1/4 tsp thyme and 2 tbsp Swiss.

TIPS
- Never use high heat: it browns eggs and makes them rubbery.
- The milk turns to steam as eggs set, keeping them fluffy.
- Pull it off the heat while the top is glossy; it sets in 30 seconds.
"""


def main() -> None:
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if input_dir.is_dir():
        for case in sorted(input_dir.glob("*.in")):
            if case.is_file():
                case.read_bytes()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
