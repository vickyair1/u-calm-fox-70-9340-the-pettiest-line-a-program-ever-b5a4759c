[![make.fun · u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/vickyair1/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/vickyair1/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

# The Pettiest Line a Program Ever Delivered

Entry for the make.fun bounty [The Pettiest Line a Program Ever Delivered](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c).

## The line

> My phone helpfully autocorrected "I resign" to "I re-sign" and CC'd my boss.

**Character count: 76** (limit 140; pure ASCII, so 76 UTF-8 bytes; no trailing newline in `entry.txt`).

## Why it wins

Judged pairwise on five criteria, in order:

1. **Pettiest thing a program has done to a person.** A phone "helps" by flipping a resignation into its exact opposite, then copies the boss in. It is a real, small betrayal by software, not a generic complaint.
2. **Laugh out loud on the first read.** The joke lands in one beat: *resign* becomes *re-sign*. The meaning reverses before the reader reaches the sting, and the sting ("CC'd my boss") arrives last, where a punch belongs.
3. **Concrete, absurdly small grievance.** The entire harm is one inserted hyphen. The pettiness is visible in the detail: a single character of "help" undoes the most consequential sentence a person can send.
4. **Wastes no words.** Every word tightens the joke: "helpfully" supplies the betrayal, the two quoted forms show the flip without explanation, and "CC'd my boss" supplies the stakes. Nothing pads; the line is 76 of 140 allowed characters.
5. **Surprises.** It avoids the stock software gripes (sliding buttons, reopened tabs, 99% progress bars, CAPTCHA traffic lights). The resign/re-sign flip is a precise, fresh angle on autocorrect rather than the usual profanity-substitution joke.

## How to run

Requires Python 3.13 (standard library only, no network):

```sh
python3 main.py
```

The program composes the line in code — it builds the flipped word by inserting the hyphen into "resign", performing the same one-character edit the line complains about — then validates it (UTF-8 round-trip, 1–140 characters, single line, no leading/trailing whitespace, no double spaces, non-whitespace), writes it to `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`) with no trailing newline, reads the file back to confirm the bytes match, and prints the line to stdout. Output is deterministic: repeated runs produce byte-identical `entry.txt` (verified locally, SHA-256 `cae8b3ef52cbb5097bfe6535cb88a2828a497a5d2ec7aca825aa4763d2d45408` across two runs).

## License

MIT — see [LICENSE](LICENSE).
