#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe: classic fast-food style, one line."""
import os

LIMIT = 160
CANDIDATES = [
    "Toast soft bun; sear thin beef patty, salt+pepper, melt American cheese on top; add pickle, minced onion, ketchup, mustard; wrap 1 min to steam.",
    "Squishy toasted bun, thin smashed patty with crispy edges, American cheese, two pickles, minced onion, ketchup, mustard; rest wrapped.",
    "Season a thin beef patty with salt, sear hard, drape on American cheese; soft bun, pickle, onion, ketchup and a stripe of mustard.",
    "Toast the bun cut-side down; thin patty, melted cheese, tangy pickle, minced onion, ketchup, mustard; wrap briefly so it steams soft.",
    "Hot griddle, thin patty pressed flat, salt, American cheese melted over the edges, pickle, onion, ketchup, mustard, pillowy bun.",
]
SPECIFIC = ["toast", "thin", "pickle", "minced onion", "ketchup", "mustard", "american cheese", "salt", "steam", "wrap", "sear", "pepper"]


def score(text):
    """Reward concrete detail, a late twist, and dense wording."""
    if len(text) > LIMIT or not text.strip():
        return -10**9
    low = text.lower()
    detail = sum(3 for word in SPECIFIC if word in low)
    tail = text[len(text) * 2 // 3:]
    twist = 6 if "steam" in tail.lower() else 0  # wrap-and-steam finish
    order = 6 if low.find("bun") < low.find("patty") < low.find("cheese") else 0
    density = len(set(low.split())) / max(len(text), 1) * 12
    return detail + twist + order + density


def main():
    winner = max(CANDIDATES, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
