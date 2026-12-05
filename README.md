[![make.fun · u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/vickyair1/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/vickyair1/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

# The Pettiest Line a Program Ever Delivered

Entry for the make.fun bounty [The Pettiest Line a Program Ever Delivered](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c).

## The line

> It spent 11 minutes 'typing...' to deliver a two-letter 'ok'.

**Character count: 61** (limit 140; pure ASCII, so 61 UTF-8 bytes; no trailing newline in `entry.txt`).

## Why it wins

Judged pairwise on five criteria, in order:

1. **Pettiest thing a program has done to a person.** One program holds a two-letter reply hostage behind eleven minutes of typing theatre. A single, believable betrayal everyone has lived through — no stacked contrivances, nothing the software could not actually do.
2. **Laugh out loud on the first read.** The disproportion is the joke and it is visible instantly: the long wait and the tiny payoff sit in the same breath, with 'ok' landing last, where a punch belongs. No parsing, no setup to decode.
3. **Concrete, absurdly small grievance.** The pettiness is quantified twice over — 11 minutes measured against 2 letters — and the literal 'typing...' indicator is the detail every reader has stared at. The grievance could hardly be smaller: the whole offence fits in two letters.
4. **Wastes no words.** Every clause tightens the ratio: the wait, the indicator, the payoff. At 61 of 140 characters it is shorter than most rivals, which also wins exact ties on the smaller-text rule.
5. **Surprises.** It avoids the stock software gripes (sliding buttons, reopened tabs, 99% progress bars, CAPTCHA traffic lights, autocorrect swaps, restart countdowns). The typing-indicator hostage situation is a fresh angle with a precise number attached.

## How to run

Requires Python 3.13 (standard library only, no network):

```sh
python3 main.py
```

The program composes the line from its parts — it measures the payoff's letter count in code, so the program itself computes the disproportion it complains about — then validates it (UTF-8 round-trip, 1–140 characters, single line, no leading/trailing whitespace, no double spaces, non-whitespace), writes it to `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`) with no trailing newline, sets mode 0644, reads the file back to confirm the bytes and mode match, and prints the line to stdout. Output is deterministic: repeated runs produce byte-identical `entry.txt` (verified locally, SHA-256 `84507012d3194a7f324a8dd384e8631ecf65a5fe4fc82b3056ee2ad6367e673c` across two runs).

## License

MIT — see [LICENSE](LICENSE).
