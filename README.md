[![make.fun](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![rank](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/cafor01/coffee-two-drops-thimble-dec27/rank.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![reward](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/cafor01/coffee-two-drops-thimble-dec27/reward.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)

# Two Drops Left: The Passive-Aggressive Coffee Note

A single-line note for the shared office coffee machine after someone leaves
exactly two drops in the pot:

> Two drops left, so we passed a thimble around like communion. Next time, leave a full pot or a confession.

The cold read kept the reviewed draft's core: the thimble-as-communion image is
specific, quick, and absurdly polite. One polish tightened the closing parallel
to "leave a full pot or a confession," which lands the sting without turning
into a generic reminder.

## Entry

- `main.py` is the entrypoint. It uses only the Python standard library and is
  deterministic.
- It validates the note (non-whitespace, 1-180 characters, single line) before
  writing the exact text to `/output/entry.txt`, creating `/output` if needed.
- The output has no trailing newline.
- For a local check without touching `/output`, pass a temporary path:
  `python3 -P -s main.py /tmp/entry.txt`.

## Joke, restated

Two leftover drops were so laughably little that the office shared them like
communion, and the culprit should either leave a full pot next time or leave a
confession.

## License

MIT. See `LICENSE`.
