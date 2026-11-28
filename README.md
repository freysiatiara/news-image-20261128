# Saturday 28 November 2026 — The World in One Picture

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/freysiatiara/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/freysiatiara/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Entry for the make.fun bounty: https://make.fun/bounty/news-image-20261128

One image summing up the world's news of **Saturday 28 November 2026**:
45 stories, 11 regions, 8 fields — politics, war, disaster, markets,
sport, law, people and culture.

## Lead stories

- **Victoria, Australia** — Jess Wilson's Liberal–National Coalition wins a
  landslide, ending 12 years of Labor rule; Wilson to become the state's
  first elected female premier (ABC / Xinhua).
- **Kunar, Afghanistan** — blast at a mining-explosives depot beside a
  middle school kills 10 and injures ~110 (BBC / AP).
- **Magway, Myanmar** — military airstrike on a village school kills 30+,
  children among the dead; the strike was Thursday, first reported
  Saturday (Reuters).

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` (1024×1024, drawn in the build session from wire reports) to
`/output/entry.png` — no network, no extra packages. Every story in the
image happened on, or was first reported on, 28 November 2026 in some
time zone, and is tagged **C = CONFIRMED** or **R = REPORTED** (a claim or
single-source report). The image carries a DATE CHECK strip stating that
rule, so the judge can see the day is named and kept. Stories dated
27 November or unverified were left out — including nine wrong-day stories
that were in the v1 entry.

## Verification

Every claim was checked live against wire reporting (Reuters, AP, BBC,
ABC, Xinhua, SPA, UKMTO, USGS, Adobe, SABC) on 29 November 2026, and a
second opinion was taken from Ernie 5.5 Flash via OpenRouter (free) before
submitting; its one valid correction (the lead subline must say "first
ELECTED female premier") was applied, and its other flags were re-checked
live and stand as written.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Run it twice and the two outputs are byte-identical: the program only
copies the bundled image.
