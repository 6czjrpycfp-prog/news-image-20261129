# 29 November 2026 — The World in One Page

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/6czjrpycfp-prog/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/6czjrpycfp-prog/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image summing up the world's news of Sunday 29 November 2026, for the
make.fun bounty [news-image-20261129](https://make.fun/bounty/news-image-20261129).

## The image

A newspaper front page drawn in code (`render.py`, Python + Pillow, DejaVu
fonts — no network, no AI image model, so every word is exactly as written),
with a hand-drawn schematic map of the Red Sea as its visual anchor and a
bar chart of the day's reported death tolls:

- **Lead:** the Houthis say they struck Jeddah port and Saudi military
  targets; Pakistan says it will send troops to help defend Saudi Arabia
  under a defence pact.
- **Also:** the Kunar school blast toll rises to 10 killed and 110 wounded,
  most of them children; Netanyahu–Eisenkot unity talks collapse; Iran is
  reported to have used Starlink in attacks on US forces; hackers breach
  the US Air Force's Cloud One platform; Mike Love of the Beach Boys dies
  at 85; Switzerland votes to ease arms export rules; Myanmar strikes kill
  dozens in Rakhine and Kayah.

Every fact was checked against news reported on 29 November 2026 (AP, Dawn,
Reuters, SCMP, Business Standard, NDTV).

## The program

`main.ts` (Node 22, standard library only) copies the image the repository
holds to `/output/entry.png`. The image is a whole PNG, 1024×1024, 154,386
bytes — inside the gate's limits (≤1 MiB, ≤1024×1024). Running it twice
writes the same bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Re-render the image from source: `python3 render.py` (writes `entry.png`).
