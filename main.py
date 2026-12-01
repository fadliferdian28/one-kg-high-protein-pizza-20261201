# SPDX-License-Identifier: MIT
import os
from pathlib import Path

PITCH = (
    "One kilo of pizza, 144 g of protein, and a crust worth craving. "
    "Mix 300 g bread flour (36 g), 100 g Greek yogurt (10 g), 110 g warm water, "
    "7 g yeast and 6 g salt; knead 5 minutes, rest 1 hour. "
    "Stretch it over an oiled tray. "
    "Whizz 60 g passata with 100 g cottage cheese (11 g), garlic and oregano; spread it on. "
    "Top with 180 g shredded cooked chicken (56 g), 100 g low-moisture mozzarella (22 g), "
    "25 g parmesan (9 g) and 15 g sliced peppers. "
    "Bake at 250°C for 12-15 minutes, until the rim blisters and the cheese turns molten and golden. "
    "One kilo, 144 g protein, zero compromise."
)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(PITCH, encoding="utf-8")
