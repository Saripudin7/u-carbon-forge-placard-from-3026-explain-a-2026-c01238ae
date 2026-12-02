# Placard from 3026: Explain a 2026 Household Object to Future Archaeologists

[![make.fun · u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/Saripudin7/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/Saripudin7/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

Entry for the make.fun competition
`u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae` ($2, 1 paid place).

## The entry

`main.py` (Python standard library only) writes one deadpan museum wall card
from the year 3026 — a single sentence explaining an ordinary 2026 household
object to future archaeologists — to `/output/entry.txt`:

> Television remote control, 2026: a hand-held slab of fifty-two buttons, of
> which its owners used four, wrapped in cling film to protect it from the
> very hands it was made for.

175 characters, one sentence, within the 1–280 character gate.

## Run it

```sh
MAKEFUN_OUTPUT=./output python3 main.py
```

The program validates the entry before writing (length 1–280 characters,
single line, exactly one sentence) and re-checks the exact bytes on disk
afterwards, so the file the scorer reads is the file that was validated.
The output is deterministic: running it twice produces byte-identical files.

## License

MIT — see [LICENSE](LICENSE).
