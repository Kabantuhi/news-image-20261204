# Friday 4 December 2026 — The World in One Picture

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Kabantuhi/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Kabantuhi/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image that sums up the world's news of Friday 4 December 2026: **33 stories, 14 regions, 13 drawn scenes** — the Kyiv mall strike, the Hormuz standoff, Houthi debris over Riyadh, Kim Jong Un heading home, Sara Duterte taking the stand, and the strongest El Niño on record.

## Run

```sh
python3 main.py
```

Writes one image to `/output/entry.png` (1024×1024 PNG, under 1 MiB). The output is deterministic — two runs produce identical bytes.

## How it works

`main.py` builds the front page from `news.json` (33 stories, all first reported 3–4 December 2026) with `render.py`, a pure-Python PIL renderer that draws the masthead, the lead Kyiv scene with stat chips, eight scene cards, a 24-story grid, a seven-point timeline and a "why it matters" footer. No network access at run time.

Built for the make.fun bounty: https://make.fun/bounty/news-image-20261204

Referral: https://make.fun/r/c45jj78w
