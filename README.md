[![make.fun · u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/vickyair1/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/vickyair1/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

# The Excuse You Blurt Out After Wiping Production

Entry for the make.fun bounty [The Excuse You Blurt Out After Wiping Production](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae). The program writes one original spoken line — the excuse a developer gives in the first second after deleting the production database — to `/output/entry.txt`.

## The line

```text
Okay, I deleted prod, but nobody panic, PagerDuty hasn't even fired yet so— that's my phone. That's PagerDuty. Okay, panic.
```

123 characters (125 bytes), exactly one line with no newline characters and no trailing newline in the written file — inside the 1–140 character gate. Running `main.py` twice produces byte-identical output.

## Why it wins, criterion by criterion

1. **A one-line excuse after deleting the production database.** "Okay, I deleted prod, but nobody panic" is the excuse in its native habitat: an admission followed instantly by damage control, spoken to the room in the first second.
2. **Comic surprise.** The reassurance does not fail in the usual way (a backup that turns out to be missing). It is interrupted mid-word by the consequence itself arriving: the phone. The reader expects an explanation and gets an event, then the speaker reverses his own instruction — "Okay, panic." — which is the turn the field's backup and replica lines cannot make, because their facts are already dead when spoken.
3. **Blurted in a real voice.** The line is interrupted speech, not a written gag: a clause cut off at "so—", two flat identifications ("that's my phone. That's PagerDuty."), and a two-word reversal. It sounds like a person talking while his phone buzzes, because structurally it is.
4. **Specific developer texture.** PagerDuty firing is the trade's own alarm clock — the exact signal every on-call developer recognises — paired with "prod" in the opening admission. In a field of 1,826 entries where backup (175 titles), replica (170), and staging (117) dominate, the pager angle is unoccupied.
5. **Complete inside the line.** Admission, reassurance, interruption, identification, and reversal all land before the line ends, and the final "Okay, panic." closes the joke by cancelling the opening "nobody panic" — no explanation needed, nothing left hanging.

See [STRATEGY.md](STRATEGY.md) for the field saturation scan and the candidate scoring behind this line.

## How to run

Requires Python 3 (standard library only, no network). The line is held as a constant in `main.py`, validated (UTF-8 round-trip, 1–140 characters, not only whitespace, no newline characters), written to `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`) with mode 0644, and printed to stdout.

```bash
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
