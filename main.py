#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe.

Beginner 100 g perfume recipe inspired by Santal 33 notes: sandalwood, cardamom, iris, violet, ambrox, leather, papyrus and cedar, with maceration and patch-test steps.
"""
import os

TEXT = (
    "Santal-inspired kitchen perfume, 100 g batch. Weigh into a clean glass bottle: perfumer's alcohol 79 g, sandalwood oil 6 g, cedarwood oil 4 g, ambrox 3 g, leather accord 2.5 g, iris accord 2 g, cardamom oil 1.5 g, violet leaf accord 1 g, papyrus accord 1 g (total 100 g). Add the heavy base first (sandalwood, cedar, ambrox, leather, papyrus), swirl, then iris and violet, then cardamom last so the bright spice stays on top; top up with the alcohol, cap and label with the date. Macerate 4 weeks in a dark cupboard, shaking gently every 2-3 days, then rest 1 week untouched and decant through a coffee filter if cloudy. The dry-down should read creamy sandalwood and cedar with a leathery, papery warmth and a cardamom sparkle. Safety: patch test one drop on the inner forearm, wait 24 hours, and stop if it itches or reddens; keep off broken skin and away from eyes, never ingest, keep away from flame while macerating."
)

# Entry cap is 1000 characters including the newline.
assert len(TEXT) + 1 <= 1000


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-23: rechecked grams sum to 100 g and the patch-test warning is present.

# Revision 2026-12-23 pm: re-ran it in the afternoon sweep; grams and patch test rechecked.
