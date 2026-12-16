#!/usr/bin/env python3
"""Save the Burnt Rice entry — program/v1.

Gate: /output/entry.txt UTF-8, 1..280 characters (written text incl.
trailing newline), not only whitespace. Brief requires exactly three
short steps in English.

Judge criteria, most important first:
1. Three-step rescue saving the edible top layer of scorched rice.
2. Practical right now: pot, lid, spoon, bowl, towel or stove at hand,
   no gadget, no shopping trip.
3. Keeps texture fluffy and separate, not mushy, wet or crushed.
4. Cuts burnt smell and keeps charred bits out of the saved rice.
5. Short and clear, each step easy in order, no wasted words.

Candidates considered:
A. Stir in water, scrape bottom, re-steam until soft.
   C2 easy but C4 fails (stirring spreads char and smell through the
   pot) and C3 fails (added water turns saved rice mushy). Rejected.
B. Transfer top layer, cover with damp towel, rest 10 min, fluff.
   C4 partly (no char carried over), C2 strong (towel/lid only), but
   the damp towel steams the rice wet (C3 risk) and does little for
   smoke smell already in the grains (C4 incomplete).
C. Off heat, don't stir; spoon top rice to a bowl stopping 2 cm above
   the black bottom; white bread on top under a lid 5 min to pull the
   burnt smell, discard bread; fluff with fork, serve at once, no water.
   C4 both halves (2 cm stop excludes char, bread absorbs smoke),
   C3 protected by "no water" + gentle fork fluff, C2 spoon/bowl/lid/
   bread are kitchen staples, C5 three numbered steps, each one action.

Winner: C. It is the only candidate that solves smell and char as two
separate problems while explicitly protecting texture.

Revision pass: draft 1 said "scoop out the good rice" (no char margin,
C4 vague) and "steam to refresh" (C3 wet risk). Revised to the 2 cm
stop, bread absorb step with a 5-minute time, and a closing "add no
water" guard; trimmed adjectives to fit 280 chars with headroom.
"""
import os

ENTRY = """1. Off heat; don't stir. Spoon top rice into a bowl, stopping 2 cm above the black bottom.
2. Lay white bread on top, cover 5 minutes, discard bread to lift burnt smell.
3. Fluff with a fork, serve at once; add no water, keep grains separate."""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 280, f"length {len(text)} out of 1..280"
    assert text.strip(), "empty entry"
    lines = [ln for ln in text.strip().splitlines() if ln.strip()]
    assert len(lines) == 3, f"must be exactly 3 steps, got {len(lines)}"
    assert lines[0].startswith("1. ") and lines[1].startswith("2. ") and lines[2].startswith("3. "), "steps must be numbered 1-3"
    assert "don't stir" in text, "missing no-stir guard"
    assert "2 cm above" in text, "missing char margin"
    assert "white bread" in text and "5 minutes" in text, "missing deodorize step"
    assert "add no water" in text, "missing texture guard"
    assert "Fluff with a fork" in text, "missing fluff step"

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
