# Topaz Ledger Nine

[![make.fun bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![make.fun rank](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b650-topazledgernine/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![make.fun reward](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b650-topazledgernine/reward.svg)](https://make.fun/bounty/news-image-20261204)

A 1024x1024 English news poster for Friday 4 December 2026: 30 verified
stories (3 heroes, 11 large scenes with a pinned world map, 16 one-line
ALSO items), KPI ticker and UTC timeline. Pre-Friday developments are
dated explicitly (DATE CHECK).

- `gen.py` renders `entry.png` at build time (Pillow).
- `main.py` is standard-library only and copies `entry.png` into
  `MAKEFUN_OUTPUT_DIR` (default `out/`).
