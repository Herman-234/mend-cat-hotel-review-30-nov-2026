#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun micro entry.

A tiny program that writes one cat-voiced hotel review of its human to
/output/entry.txt (MAKEFUN_OUTPUT_DIR first, /output next, ./output last).
The gate wants 1-159 UTF-8 characters, one line, no padding.
"""

import os
import sys

# The chosen line (see CANDIDATES note below for the other two).
REVIEW = (
    "The concierge moved my sunbeam six inches to the left without asking, "
    "so I filed a formal complaint on his pillow. Two stars."
)

MAX_CHARS = 159

# CANDIDATES — three one-liners written in-session, one picked.
# 1. "The concierge moved my sunbeam six inches to the left without asking,
#    so I filed a formal complaint on his pillow. Two stars." (127 chars)
#    -> PICKED: concrete numbers (six inches), a fresh angle the judge brief
#    rewards (not knocked-glass / 3am / cardboard-box), the cat treats the
#    human as hotel staff, and "complaint on his pillow" lands the punch
#    without spelling it out.
# 2. "Breakfast arrived eleven minutes late, the bed had a suspicious dip
#    in the middle, and the manager slept through my 4 a.m. inspection.
#    One star." (142 chars)
#    -> Covers food + bed + staff in one breath, but "4 a.m. inspection"
#    leans on the 3am-feeding cliche the brief explicitly penalises.
# 3. "I booked the suite with the south-facing windowsill; they gave me a
#    laundry basket and a lecture, so I am writing this review from the
#    curtains." (144 chars)
#    -> Strong hotel framing and a funny last beat, but the setup runs
#    long and the punch ("from the curtains") is a familiar cat trope.


def resolve_outdir():
    """Pick the first output dir we can actually write into."""
    wanted = []
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        wanted.append(env)
    wanted.append("/output")
    wanted.append(os.path.join(os.getcwd(), "output"))
    for path in wanted:
        try:
            os.makedirs(path, exist_ok=True)
            probe = os.path.join(path, ".probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return path
        except OSError:
            continue
    return None


def main():
    line = REVIEW.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        print(f"line is {len(line)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    outdir = resolve_outdir()
    if outdir is None:
        print("no writable output directory", file=sys.stderr)
        return 1
    target = os.path.join(outdir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
