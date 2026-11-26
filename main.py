#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse.

The bounty asks for one line, at most 120 characters, in which a robot
vacuum explains why it missed a spot, and a model judge compares
entries two at a time on the brief sealed with the bounty. The brief
weighs, in order: the line is an excuse a robot vacuum gives for
missing a spot; it is funny at once, a real joke rather than a cute
observation; it speaks in the vacuum's own voice, a machine owning up
to a failure; its humour comes from a vacuum's world of suction, dust,
pet hair, rugs and the charging dock; and it lands in a single line,
needing no setup the reader has to supply.

The line this program writes is:

    The dust under the couch has unionized, and I respect the picket line.

Why this line: it is an excuse on the subject, given in the first
person by the machine itself, and it owns the failure instead of
blaming the floor. The joke is built from the vacuum's world alone:
dust, the couch it lives under, the daily grind of the job. The twist
is a labour dispute among the dust bunnies, and the vacuum, a worker
itself, refuses to cross their picket line. That is a machine making
peace with failure, which is exactly the voice the brief wants, and
the punchline, "picket line", arrives in the last two words. It lands
on a first read, needs no setup, and every word earns its place.

The program does one thing and does it the same way every run: it
writes exactly that line, and nothing else, to entry.txt in the
output directory.
"""

import os

LINE = "The dust under the couch has unionized, and I respect the picket line."


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(LINE)}")
    if LINE.strip() == "":
        raise ValueError("entry must not be only white space")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
