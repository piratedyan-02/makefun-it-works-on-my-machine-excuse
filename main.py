#!/usr/bin/env python3
"""Write one excuse line to /output/entry.txt.

Entry for the make.fun bounty "It Works on My Machine: One Line Excuse"
($2, https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: the excuse right after "it
works on my machine" when it clearly does not work anywhere else. A
specific confession beats a generic joke, so it names the exact things
that differed (the 3 a.m. deploy's .env, a warm Redis cache), the exact
hour it broke (9:04), and the exact person watching (Dave).
"""

import os
from pathlib import Path

LINE = (
    "It works on my machine \u2014 because my machine still has the "
    "3 a.m. deploy's .env, a warm Redis cache, and Dave nodding at 9:04 "
    "while prod was already on fire."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
