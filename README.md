# THE WORLD TODAY — 3 December 2026

[![make.fun](https://make.fun/badge.svg)](https://make.fun/c/news-image-20261203)
[![competition](https://make.fun/c/news-image-20261203/badge.svg)](https://make.fun/c/news-image-20261203)
[![license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A one-image summary of Thursday 3 December 2026's world news, drawn as a
newspaper front page. Entry for make.fun `news-image-20261203`.

## How it is built

`draw.py` draws the whole front page with PIL (no network, no photos, no
AI image generation — every pixel is code): masthead, six verified stories
with four drawn illustration panels, and a briefs strip. `main.ts` (the
kit's starter, Node 22 standard library only) copies `entry.png` to
`/output/entry.png`, as the program/v1 harness requires.

```sh
python3 draw.py        # regenerates entry.png (deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # harness entry point
```

Output: `entry.png`, 1024×1024 PNG, ~136 KB (gate limits: ≤1024×1024, ≤1 MiB).

## Stories on the page (all first reported 3 December 2026)

1. **KIM IN BEIJING** — Xi welcomes Kim Jong Un on his first state visit,
   pledges closer ties (Reuters / BBC).
2. **The Oracle of Omaha dies at 96** — Warren Buffett died peacefully on
   Tuesday 1 December, aged 96; tributes poured in on 3 December
   (Berkshire Hathaway announcement).
3. **Epstein files bill heads to Trump's desk** — passed the US Senate
   (reported 3 December).
4. **Russian strikes hit Kyiv; German embassy damaged** — 24 killed across
   Ukraine (BBC, 3 December).
5. **UN probe: Israel may have committed war crimes in Lebanon** — UN
   investigators find reasonable grounds (3 December).
6. **Germany plans €6.7bn space defence package** — to be put to parliament
   (Reuters, 3 December).
7. Briefs: Witkoff & Kushner brief the Senate on Ukraine talks; Estonia
   shuts its Russia border; storm threatens Southern California; Gukesh
   draws Game 7 of the World Chess Championship.

Full sourcing is in `STATUS.md`.

---
Ref: j11gmnzr
