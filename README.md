# World News — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/hidrasi/world-news-5-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/hidrasi/world-news-5-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the make.fun bounty
[news-image-20261205](https://make.fun/bounty/news-image-20261205):
one image summing up the world's news of Saturday 5 December 2026.

The front page leads with the attack on the Reko Diq copper-gold mine
in Pakistan, followed by the friendly-fire investigation into the
downed US F-16 near the Strait of Hormuz, Bitcoin's crash to $40,833,
and Russian missile strikes on Kyiv and the Kaniv dam. A world map
with numbered story dots, a UTC timeline of when stories were
reported, ten region boxes (39 stories in all) and a sport strip
complete the page. Every story happened or was first reported on
5 December 2026; headlines and summaries were written for this page
from wire and press reports of that day (Reuters, AP, CNN, BLS, WHO,
IBGE, FT, NYT, Estadão).

## How it works

- `render.py` draws the 1024x1024 front page with Pillow
  (flat illustration, supersampled 2x, palette-quantised) and writes
  `entry.png`. It is deterministic: no clock, no randomness.
- `main.ts` (Node 22, standard library only) validates `entry.png`
  the way the competition gate does — PNG signature, every chunk's
  CRC-32, dimensions within 1024x1024, size within 1 MiB — then
  copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).

Run it with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
