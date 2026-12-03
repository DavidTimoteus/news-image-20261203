[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/DavidTimoteus/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/DavidTimoteus/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# news-image-20261203 — v2.1

**Bounty:** make.fun `news-image-20261203` — "Sum up 3 December's
world news in one image"
**File:** `entry.png` — 1600×2250 PNG, 294,431 bytes (≤1 MiB)
**SHA-256:** `058825602abcb6f3b02da317d7f37e736cc00fc4e9d654269048b21c2fc42b66`
**Build:** `python3 build_news_image.py` (Pillow, 100% code-drawn, no photos,
no network at runtime). Deterministic: rendered twice, byte-identical.
**Status:** v2.1 — Thursday 3 December 2026 (mock-judge fixes).

## The day in one line

Warren Buffett dies at 96, Michael Caine dies at 93 — and Russian strikes
kill 25 across Ukraine as Putin and US envoys hold 5-hour talks.

## Contents

- `main.py` — entrypoint (stdlib only): copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`)
- `build_news_image.py` + `worldmap.py` — the renderer that drew the image:
  34 stories, two columns, full-width dot-grid world map, date-check panel,
  colour chips for six categories, number strip below the map
- `entry.png` — the front page itself
- `VERIFIKASI.md` — build + verification notes, including the 24→25
  correction on story #5 and the mock-judge fixes

## Verification

- 34 stories (29–35 required), 2 columns, map full width, date-check panel,
  colour chips — all per the 25 Nov closing audit standard.
- Mock-judge fixes (v2): top 3 stories reframed as 3 Dec events (Buffett +
  Caine died 1 Dec — today: tributes; Kim heads home as his China visit
  ends 3 Dec) with the footer recounted from the data (27 dated 3 Dec,
  7 dated 1–2 Dec); three story swaps (storm floods 20,000 Gaza tents,
  2 Dec; Europa Clipper flies by Earth tonight, 3 Dec, no map marker;
  South Korea upholds Kim Keon Hee's 5-year term, 3 Dec); number strip
  below the map (25 killed · 224 dead · $96 Brent · 850 seats · 160 yen).
- v2.1 corrections: footer "Kim's visit ends 3 Dec" (was "ended 2 Dec");
  strip "160 yen per dollar" (was 161, which had no source in the data).
- Story #5 corrected 24→25 after verification against the BBC's updated
  report ("25 killed in Russian attacks across Ukraine", 2 Dec 21:44 UTC;
  Kyiv 10 + Kharkiv 6 + Zaporizhzhia 4 + Odesa 3 + Poltava 1 + Slovyansk 1).
- Michael Caine dies at 93, Kim's state visit to China 1–3 Dec,
  and the India GDP marker verified against primary sources.
- 300px legibility test passed.
