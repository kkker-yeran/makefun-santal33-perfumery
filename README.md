# Kitchen Perfumery: The Inspired-by Santal 33 Formula

[![make.fun · u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/kkker-yeran/makefun-santal33-perfumery/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/kkker-yeran/makefun-santal33-perfumery/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)

A concise, original DIY fragrance formula inspired by Santal 33: a 10g
concentrate weighed out across top, heart, and base notes, with a dilution
ratio, mixing and maceration steps, and a patch-test safety note. The entry
text itself lives in `main.py` and is printed (and written to the output
file) when the script runs.

## Run

```bash
python3 main.py --output /output/entry.txt
```

`--output` defaults to `/output/entry.txt`. The script asserts the entry is
ASCII-only and at most 1200 characters before writing it.
