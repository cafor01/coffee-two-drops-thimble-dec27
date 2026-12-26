[![make.fun](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![rank](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/cafor01/coffee-two-drops-thimble-dec27/rank.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![reward](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/cafor01/coffee-two-drops-thimble-dec27/reward.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)

# Two Drops Left: The Passive-Aggressive Coffee Note

A single-line note for the shared office coffee machine after someone leaves
exactly two drops in the pot:

> Two drops left, so we passed a thimble around like communion. Next time, brew a pot or leave a confession.

The cold read kept the earlier reviewed draft exactly: the thimble-as-communion
image is specific, quick, and absurdly polite, while "brew a pot or leave a
confession" lands the sting without turning into a generic reminder.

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
communion, and the culprit should either brew a full pot next time or confess.

## License

MIT. See `LICENSE`.
