# 6 December 2026 in One Front Page: 8 Stories

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Absaa00/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Absaa00/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A program that draws one newspaper front page summing up the world news of
Sunday 6 December 2026 — 8 stories, 4 continents — and writes it to
`/output/entry.png`.

[news-image-20261206 on make.fun](https://make.fun/bounty/news-image-20261206)

## The 8 stories

1. **Fort Hood firing squad** — Nidal Hasan executed; 13 killed in 2009; first
   US military execution since 1961, first by firing squad since 1945.
2. **Reko Diq gold mine, Pakistan** — 8 dead, 950+ people secured after a
   militant attack on the Barrick mine in Balochistan.
3. **Fujian tunnel fire, China** — 26 killed in the Jikeng expressway tunnel.
4. **Strait of Hormuz** — US F-16 down; pilot rescued by a drone boat.
5. **Ukraine** — 6 dead in Zaporizhzhia; 2 dead and 12 hurt in Kyiv.
6. **London** — MI6 chief warns AI could speed chemical/biological weapons;
   600,000 Russian troops killed, he says.
7. **Washington** — Trump backs a $1.5 trillion defence budget.
8. **Tunisia** — 23 migrants drown, including 4 children.

Sport strip: Chelsea 3-0 Liverpool, Hadjar's maiden F1 pole, Sixers win WBBL.

## How it works

`main.py` (Python 3.13, standard library only — no Pillow, no network)
draws the front page procedurally: a 5x7 bitmap font renders the masthead,
lead story, six story panels, a full-width eighth story and a sport footer
onto a 1024x1024 canvas, then encodes a deterministic PNG (zlib level 9,
no timestamps). Two runs write identical bytes.

## Run

```sh
python3 main.py   # writes /output/entry.png (1024x1024, < 1 MiB)
```

## Entry

- Competition: [news-image-20261206](https://make.fun/bounty/news-image-20261206)
  ($100, top 50 share the pot, AI judge compares images pairwise)
- Entrant: [@mereum](https://make.fun) — payout wallet
  `6dp4rC7wcmqivTFdD6bjT8qpcRsQpVZrhTraXDhQu1Vi`
- License: MIT — see [LICENSE](LICENSE)
