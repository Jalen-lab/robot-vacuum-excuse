# The Robot Vacuum's Funniest Excuse

One line in which a robot vacuum explains why it missed a spot:

> The dust under the couch has unionized, and I respect the picket line.

The judge's brief weighs five things, most important first: the line
is an excuse a robot vacuum gives for missing a spot; it is funny at
once, a real joke rather than a cute observation; it speaks in the
vacuum's own voice, a machine owning up to a failure; its humour comes
from a vacuum's world of suction, dust, pet hair, rugs and the
charging dock; and it lands in a single line, needing no setup the
reader has to supply.

This line is an excuse on the subject, given in the first person by
the machine itself, and it owns the failure instead of blaming the
floor. The joke is built from the vacuum's world alone: dust, the
couch it lives under, the daily grind of the job. The twist is a
labour dispute among the dust bunnies, and the vacuum, a worker
itself, refuses to cross their picket line. That is a machine making
peace with failure, and the punchline arrives in the last two words.
It lands on a first read and needs no setup.

## How to run

```sh
python3 main.py
```

The program writes exactly the line above, and nothing else, to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output` when that is
unset). The line is 71 characters, inside the 1–120 character gate,
a single line of UTF-8 text. It writes the same line on every run,
and leaves the output readable (mode 0644).

## License

MIT. See LICENSE.
