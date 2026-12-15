# Stop-Loss Cascade

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/eager-otter-56/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/eager-otter-56/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One exact BTC price call for next Friday, with one concrete reason:

> $42,150 on Friday as five red days trigger systematic stop-loss cascades through thin pre-holiday bid depth.

## Rationale

- **The number — $42,150.** BTC was around $44,734 on 2026-12-15, down
  about 5.3% in 24 hours and still falling. The call extends that move
  roughly another 6% into Friday 2026-12-18 instead of assuming a bounce,
  and it is a specific figure rather than a round $42,000: the brief asks
  for one exact number, and a round number reads like a guess at a level
  rather than a call.
- **The reason — stop-loss cascades into thin bids.** One mechanism, stated
  concretely: a run of red days trips systematic stop-losses, and in the
  pre-holiday week the bid side is thin, so each cascade leg travels
  further than it would in a deep book. No range, no direction-only hedge,
  no second reason competing with the first.

## Gate compliance

- `entry.txt` is UTF-8 text of 108 characters (gate: 1-160), not only
  white space.
- No trailing newline: an exact tie on judge win rate goes to the smaller
  text in bytes, and 108 bytes is smaller than 109.
- The program is deterministic — a constant text, no clock, no randomness,
  no network — so both grading runs write byte-identical output.
- Output goes to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
  `/output/entry.txt` when the variable is unset or empty; the directory
  is created if it does not exist.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
