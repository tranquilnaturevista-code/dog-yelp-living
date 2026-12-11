#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You - entry program.

Writes one plain-text line to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing).

Candidates considered, judged in the brief's order - (1) a Yelp
review of living with the owner, from the dog's point of view,
(2) a fresh laugh, no walk puns or stock kibble complaints,
(3) dog voice end to end, (4) pinned to one household by a named
habit or object, (5) rating/verdict shape without crowding the
joke. The brief also says a joke that lands early beats one saved
for a final clause, and its own examples (half-eaten slipper,
neighbour who never says hello) were avoided.

1. Couch hypocrite, three stars: Dave tells guests the couch is
   dog-free, then lifts the blanket before their car leaves the
   driveway; a hypocrite, but a warm one; table for one, nightly.
   - Good turn and Yelp shape, but the laugh waits for the second
     clause and couch-ban hypocrisy is a familiar dog-owner shape.
2. Ninety-dollar bed, three stars: Dave bought an expensive bed,
   the dog sleeps on his laundry because it smells like him, and
   he has not noticed in two years.
   - The smell logic is pure dog, yet the joke is mostly the
     setup; the verdict adds little.
3. Alarm snoozer, three stars: Dave snoozes three times, blames
   the dog for the 6 a.m. staring, but warms the blanket in the
   dryer when it rains.
   - Specific and fair, but alarm-clock material is well worn.
4. Chosen: Dave apologizes to chairs he bumps and steps over the
   dog like a rug with opinions, but on rainy nights warms the
   dog's blanket in the dryer till it smells like toast; lease
   renewed. The first clause is already the joke - the furniture
   gets an apology, the dog gets stepped over - seen literally
   from the floor up. "A rug with opinions" is the dog reasoning
   about its place in the household, the dryer-warmed blanket is
   one exact ritual no other household shares, toast is a smell
   verdict only a dog would give, and three stars plus "lease
   renewed" is the rating, complaint, and reason to return in
   Yelp form without spending characters on format.

The program validates the line against the competition gate
before writing: UTF-8 text, 1-199 characters, not only
whitespace, a single line.
"""

import os
import sys

LINE = (
    "★★★☆☆ Dave apologizes to chairs he bumps, steps over me "
    "like a rug with opinions, but on rainy nights warms my "
    "blanket in the dryer till it smells like toast. Lease renewed."
)

GATE_MIN = 1
GATE_MAX = 199


def gate_problems(text):
    """Return a list of gate failures for text ([] means it passes)."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if "  " in text:
        problems.append("entry must not contain double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("entry contains control characters")
    # A Yelp review needs its star rating: exactly five star
    # glyphs (filled ★ or empty ☆) up front, so a line that
    # lost its rating in an edit cannot slip through the gate.
    stars = text[:5]
    if len(stars) != 5 or any(ch not in "★☆" for ch in stars):
        problems.append("entry must open with a five-star rating (★/☆)")
    elif not text[5:6] == " ":
        problems.append("star rating must be followed by a space")
    elif stars.count("★") == 0:
        # A review with no filled stars gives the judge no verdict
        # to weigh against the complaint and the reason to return.
        problems.append("star rating must fill at least one star")
    return problems


def main():
    problems = gate_problems(LINE)
    if problems:
        for problem in problems:
            print("gate failure: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    # Byte-exact read-back: compare the raw UTF-8 bytes on disk
    # against the chosen line, so a stray BOM or trailing
    # newline cannot hide behind text-mode translation.
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != LINE.encode("utf-8"):
        print("entry on disk differs from the chosen line", file=sys.stderr)
        return 1
    try:
        written = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        print("entry on disk is not valid UTF-8", file=sys.stderr)
        return 1
    problems = gate_problems(written)
    if problems:
        for problem in problems:
            print("gate failure on disk: %s" % problem, file=sys.stderr)
        return 1

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
