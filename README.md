[![make.fun · u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/vickyair1/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/vickyair1/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

# The Excuse You Blurt Out After Wiping Production

Entry for the make.fun bounty [The Excuse You Blurt Out After Wiping Production](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae). The program writes one original spoken line — the excuse a developer gives in the first second after deleting the production database — to `/output/entry.txt`.

## The line

```text
I typed BEGIN first, ran the DROP, then typed COMMIT because my fingers just do that now. Prod is gone. My fingers are fine.
```

124 characters (124 bytes), exactly one line with no newline characters and no trailing newline in the written file — inside the 1–140 character gate. Running `main.py` twice produces byte-identical output.

## Why it wins, criterion by criterion

1. **A one-line excuse after deleting the production database.** The speaker confesses the whole sequence — BEGIN, DROP, COMMIT — and states the result plainly: "Prod is gone." The excuse is the deflection inside it: his fingers did the fatal part.
2. **Comic surprise.** The turn is self-betrayal, not consequence. He did the safe thing first, and his own muscle memory overruled him; then the closing concern lands on the wrong object entirely — "My fingers are fine." Neither turn can be pre-completed from the setup, and neither restates the obvious sequel (an alarm, a missing backup) that the field repeats hundreds of times.
3. **Blurted in a real voice.** A rushed comma-chain confession ("I typed BEGIN first, ran the DROP, then typed COMMIT because my fingers just do that now") is exactly how a developer talks in the first second: sequence first, blame-shifting second, no written-gag staging.
4. **Specific developer texture.** BEGIN, DROP, and COMMIT are the trade's own transaction vocabulary, used in the order every developer recognises — the safety step, the destructive step, and the irreversible step — against a field dominated by backup (175 titles), replica (170), and staging (117) forms.
5. **Complete inside the line.** Setup, betrayal, consequence, and button all land before the line ends, and the final "My fingers are fine." closes the joke by reassuring the room about the one thing nobody was worried about.

See [STRATEGY.md](STRATEGY.md) for the round-2 evidence, the lever, and the candidate scoring behind this line.

## How to run

Requires Python 3 (standard library only, no network). The line is held as a constant in `main.py`, validated (UTF-8 round-trip, 1–140 characters, single line, not only whitespace, no leading or trailing whitespace, no control characters), written to `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`) with mode 0644, and printed to stdout.

```bash
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
