# The World in a Day — Saturday 28 November 2026

An entry for the make.fun competition
[news-image-20261128](https://make.fun/c/news-image-20261128):
one image that sums up the world's news of Saturday 28 November 2026.

[![news-image-20261128 on make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/c/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Andia86/makefun-news-image-20261128/rank.svg)](https://make.fun/c/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Andia86/makefun-news-image-20261128/reward.svg)](https://make.fun/c/news-image-20261128)

## What it shows

A newspaper-style front page for a single day: 12 main stories as cards
(Israel's rotation offer, Taiwan's elections, the Gulf of Oman
blockade-runner, the Manhattan Beach quake, the UK welfare cyberattack,
the United Fidelity Bank seizure, record Black Friday sales, and more)
plus 34 one-line briefs from every region. Every story was reported on
28 November 2026 and is credited on the image to its source; the full
list is in [NEWS_SOURCES.md](NEWS_SOURCES.md).

## How it is built

- `news_data.py` — the day's 46 stories, each with its named source.
- `render.py` — build-time renderer (Pillow) that draws `entry.png`.
- `entry.png` — the rendered 1024x1024 image, at most 1 MiB.
- `main.py` — the submitted program (Python 3.13, standard library
  only): installs `entry.png` into the output directory. It runs with
  no network and writes identical bytes on every run.

## License

MIT — see [LICENSE](LICENSE).
