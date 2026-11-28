# Saturday 28 November 2026 — The World in One Picture

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/freysiatiara/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/freysiatiara/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Entry for the make.fun bounty: https://make.fun/bounty/news-image-20261128

One image summing up the world's news of **Saturday 28 November 2026**:
36 stories, 21 places, 8 fields — politics, conflict, disaster, markets,
tech, sport, culture and courts.

## Lead stories

- **Victoria, Australia** — Jess Wilson's Liberal–National Coalition wins a
  landslide, ending 12 years of Labor rule; Wilson to become the state's
  first female premier (ABC / Xinhua).
- **Kunar, Afghanistan** — blast at a mining-explosives depot beside a
  middle school kills 10 students and injures 100+ (BBC / AP).
- **Magway, Myanmar** — military airstrike on a village school kills 30+,
  children among the dead (Reuters, opposition reports).

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` (1024×1024, drawn in the build session from wire reports) to
`/output/entry.png` — no network, no extra packages. Every story in the
image happened on, or was first reported on, 28 November 2026 in some
time zone, and is tagged **C = CONFIRMED** or **R = REPORTED** (a claim or
single-source report). Stories dated 27 November or unverified were left
out.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
