# The World in One Day — Saturday 28 November 2026

A one-image broadsheet of the world's news of **Saturday 28 November
2026** — 37 dated stories, 10 regions, 15 pictured, every one
date-checked. The page was drawn deterministically with Python + PIL
by `draw.py` from the validated story data in `data.py` and is
committed here as `entry.png` (1024×1024, under 1 MiB). The graded
entrypoint is `main.ts` — Node standard library only — which checks
the committed PNG against the file rules (signature, closing IEND
chunk, size and dimension caps) and copies it byte-for-byte to
`/output/entry.png`. An entry for the make.fun bounty
**news-image-20261128**.

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Sidik9991/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Sidik9991/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Bounty page: https://make.fun/bounty/news-image-20261128

## What's on the page

- Giant serif masthead: **SATURDAY 28 NOVEMBER 2026**, red sub-headline
  naming the three leads, and a KPI strip of six checkable numbers
  (KMT 11 · DPP 10 · nuclear yes 62% · 1,246 drones claimed · 10
  killed, 110 hurt · Coalition 49+ of 88 · Brent $91).
- **Three big pictured leads** (32% of the page), each with a key-number
  banner: Labor out after 12 years in a Victoria landslide (Coalition
  49+ of 88, Labor 54 → 5); Taiwan votes — KMT holds the cities and
  the nuclear referendum passes (7.43m yes, 62%); a blast beside an
  Afghan school kills 10 children (110 hurt).
- **Twelve small pictured panels** — Russia's claimed record drone
  night (1,246, labelled CLAIM); the Myanmar wedding strike (~20
  dead); Houthi–Saudi attacks on rival capitals; the Falklands
  tribunal (ITLOS 18–3); Netanyahu's rotating-premiership offer;
  Italy blaming an Iranian-made drone for the Kuwait deaths;
  Zelenskyy on the Trump–Putin friendship; El Niño floods in Peru and
  Ecuador; the IDF confirming the Gaza clinic strike; Estonia closing
  its Russia border; North Korean hackers laundering a $6.3bn crypto
  haul; the US women reaching the 2027 World Cup.
- A UTC timeline, a numbered pin map (15 pins, min distance 22 px), a
  counted region bar, a 22-line digest with a source printed on every
  line, and a DATE CHECK strip naming 12 stories left out because
  they belong to Friday 27 November (or, for Spain's election, to
  Sunday 29 November).
- Certainty tags on every panel face (CLAIM / REPORTED / OFFICIAL),
  with the key printed once in the footer.

## How it was built

- `RESEARCH.md` / `SOURCES.md` — every lead verified from two
  independent sources; every panel and digest line carries its source.
- `data.py` — all 37 stories, pins, KPI numbers, timeline and
  DATE CHECK items, with assertions (counts, lengths, tags) that run
  before any drawing.
- `draw.py` — fresh atlas renderer. Hard audit gate: the build FAILS
  instead of truncating — any text that cannot fit its box after
  shrinking to its floor, any pin pair closer than 18 px, or a PNG
  over 1 MiB raises. Final render: AUDIT CLEAN, zero defects; min pin
  distance 22.0 px.
- `main.ts` — Node stdlib only; validates and copies `entry.png`.
  Tested three times (two output dirs, one from another working
  directory): all outputs byte-identical (sha256
  `cf867159b2f84a20040e93d54c8783463aa30cb6e2cbbd3d21d64974bd4b1b0a`).
