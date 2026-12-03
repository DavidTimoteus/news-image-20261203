[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/DavidTimoteus/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/DavidTimoteus/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# news-image-20261203 — v1

**Bounty:** make.fun `news-image-20261203` — "Sum up 3 December's
world news in one image"
**File:** `entry.png` — 1600×2250 PNG, 286,510 bytes (≤1 MiB)
**SHA-256:** `db1806ed68f4891a974912699fb75f4277742a85a6c87ed811d0dae92986091b`
**Build:** `python3 build_news_image.py` (Pillow, 100% code-drawn, no photos,
no network at runtime). Deterministic: rendered twice, byte-identical.
**Status:** v1 — Thursday 3 December 2026.

## The day in one line

Warren Buffett dies at 96, Michael Caine dies at 93 — and Russian strikes
kill 25 across Ukraine as Putin and US envoys hold 5-hour talks.

## Contents

- `main.py` — entrypoint (stdlib only): copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`)
- `build_news_image.py` + `worldmap.py` — the renderer that drew the image:
  34 stories, two columns, full-width dot-grid world map, date-check panel,
  colour chips for six categories
- `entry.png` — the front page itself
- `VERIFIKASI.md` — build + verification notes, including the 24→25
  correction on story #5

## Verification

- 34 stories (29–35 required), 2 columns, map full width, date-check panel,
  colour chips — all per the 25 Nov closing audit standard.
- Story #5 corrected 24→25 after verification against the BBC's updated
  report ("25 killed in Russian attacks across Ukraine", 2 Dec 21:44 UTC;
  Kyiv 10 + Kharkiv 6 + Zaporizhzhia 4 + Odesa 3 + Poltava 1 + Slovyansk 1).
- Michael Caine dies at 93, Kim's first state visit to China in 15 years,
  and the India GDP marker verified against primary sources.
- 300px legibility test passed.
