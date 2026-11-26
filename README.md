# THE DAILY FRONTIER — 25 November 2026 (HEROALT)

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b10-heroalt/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b10-heroalt/reward.svg)](https://make.fun/bounty/news-image-20261125)

A hero-alt front page for 25 November 2026: **50 stories across 10 regions**, led by a
vertical space hero band instead of a dense front page.

## The three heroes

1. **Shenzhou-24** — first foreign astronaut on Tiangong: Pakistan's Muhammad Zeeshan Ali. (C)
2. **AI chip selloff** — Kospi −6.16% to 4,697.51; Samsung −9.87%, SK Hynix −11.05%. (C)
3. **Trump tariffs** — 14 partners hit, China at 20%. (C)

Plus the Bogor gold mine collapse: 9 dead, 17 trapped (25 Nov). (C)

All text on the page is in English. Canon is 25 November 2026 only.

## How it works

- `gen.py` renders `entry.png` (1024×640) with PIL at build time.
- `main.py` is **stdlib only** (os/shutil/sys/hashlib): it copies `entry.png` from the repo
  into `MAKEFUN_OUTPUT_DIR` and verifies the copy byte-for-byte with sha256.
- Every card carries a number badge and a certainty letter: C = confirmed,
  R = reported, CL = claimed.

## Run

```sh
python3 gen.py        # renders entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
