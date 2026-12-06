#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You (make.fun, program/v1).

Writes exactly one line of text, at most 120 characters, to
/output/entry.txt: the honest review a cat would give its human.

Pure Python stdlib, no I/O besides the single output write, fully
deterministic: the same line on every run.

Revision history (written, run, then improved in-session):
  v1 (106 chars): "Five stars for the warm laptop; one star because he
       locks the bathroom door like I don't pay rent in hair."
       Good concrete detail (warm laptop, locked door) and a cat's
       voice, but the punchline is a rent joke the reader has heard
       before, and the line spends half its words on setup.
  v2 (100 chars): "Warm laptop, slow food, locked bathroom door: 4/5 --
       I'd leave, but the 3am zoomies need an audience."
       Real improvement, not a tweak: review-format opening folds
       three concrete feline details into one breath, the 4/5 rating
       is the cat's verdict, and the twist turns on the 3am zoomies
       (the cat stays not out of love but because it needs an
       audience) -- fresher than the can-opener/rent material.
  v3: "slow food" -> "slow room service" — sharper image (the human
      as hotel staff, not just a slow cook); keeps the review format
      and the 4/5 verdict.
"""
import os

ENTRY = (
    "Warm laptop, slow room service, locked bathroom door: 4/5 \u2014 "
    "I'd leave, but the 3am zoomies need an audience."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
