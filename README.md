# The World Today — 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/qq7605769-a11y/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/qq7605769-a11y/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up Thursday 26 November 2026's world news, as a
newspaper front page: masthead with the date, the Cairo fuel-tanker blast
as the lead story, and six short stories (US tariffs, Strait of Hormuz
mines, Kyiv mall strike, Macy's parade postponed, UK net migration,
Houthi strike on a Saudi refinery).

`main.py` (Python 3.13, standard library only) draws the page with a
small 5x7 bitmap font and writes a deterministic 1024x1024 PNG to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). No network,
no randomness, no clock: every run writes the same bytes.

Run it: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`
