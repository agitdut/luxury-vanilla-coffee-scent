#!/usr/bin/env python3
"""Write a luxury vanilla-coffee room scent recipe to /output/entry.txt."""
import os

RECIPE = """Velvet Espresso Simmer Pot

Ingredients: 750 ml water; 3 tbsp cracked whole coffee beans; 1 vanilla pod, split and scraped (or 2 tsp extract); 1 tsp cacao nibs; 1 tbsp dark brown sugar; 2 crushed green cardamom pods; 1 strip orange peel (5 cm, no pith); 1 pinch fine salt.

Steps: 1) Toast beans and cardamom in a dry pan 60 seconds, fragrant not smoking. 2) Add water, vanilla, cacao, sugar, peel, salt. 3) Just boil, then simmer uncovered on lowest heat 20 minutes, topping up hot water if needed. 4) Rest 5 minutes; leave warm pan in room, reheat gently up to 3 days.

Scent: silky vanilla cream folded through espresso, dark cacao beneath, a whisper of cardamom and bright orange lift — a quiet hotel lounge at dusk. Room scent only; not for skin.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
