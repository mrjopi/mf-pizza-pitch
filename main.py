#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes one short pitch to /output/entry.txt (548 chars, gate 1-600).
Protein math (checkable, per 100 g label values):
  dough 560 g: 300 g strong flour (39 g) + 200 g Greek yogurt (20 g)
               + 1 egg (6 g) + 5 g yeast + 5 g salt = 65 g protein
  toppings 440 g: 100 g passata (1 g) + 150 g part-skim mozzarella (36 g)
               + 120 g diced chicken breast (37 g) + 70 g mushrooms (2 g)
  total: 1,000 g pizza, 141 g protein; per slice (8): 125 g, 17.6 g protein.
Bake: home oven 250 C, 12-14 min, cheese blistered brown, base taps hollow.
"""

import os

ENTRY = (
    "One kilo of pizza, 141 grams of protein \u2014 and the crust does the "
    "heavy lifting. The dough is 300 g strong flour, 200 g Greek yogurt "
    "and one egg: 65 g of protein before a topping touches it. Spread "
    "100 g passata, 150 g part-skim mozzarella (36 g), 120 g diced "
    "chicken breast (37 g) and 70 g mushrooms. Bake at 250 \u00b0C for "
    "12\u201314 minutes, until the cheese blisters brown and the base taps "
    "hollow. Rest 2 minutes, slice into 8. Every slice is 125 g and "
    "almost 18 g of protein \u2014 a whole pizza that eats like a cheat "
    "meal and counts like a chicken breast."
)


def check_entry() -> None:
    """Self-check gate: entry.txt must be UTF-8, 1-600 chars, non-blank,
    and byte-identical to ENTRY."""
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        text = f.read()
    assert text, "entry.txt is empty"
    assert text.strip(), "entry.txt is only whitespace"
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    assert text == ENTRY, "entry.txt content differs from ENTRY"
    print(f"ok: gate passed ({len(text)} chars, 1-600)")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"ok: entry.txt written and verified ({len(ENTRY)} chars)")
    check_entry()


if __name__ == "__main__":
    main()
