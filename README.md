[![make.fun competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/dudukuyz/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/dudukuyz/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# THE GLOBAL LEDGER — Thursday 3 December 2026

A front page for a fictional newspaper summing up the world's news of Thursday 3 December 2026, built for the [make.fun news-image-20261203 bounty](https://make.fun/bounty/news-image-20261203).

Lead story: **BUFFETT DEAD AT 96** — tributes pour in for Warren Buffett, the investor who built Berkshire Hathaway into an empire, as successor Greg Abel pledges the culture will endure. Also on the page: the Epstein Files Transparency Act II reaches President Trump's desk, Nepal's August flood toll nearly doubles to 5,366, a storm drowns 20,000 shelters in Gaza, Kim Jong Un meets Xi Jinping in Beijing, Michael Caine dies at 93, and Papua New Guinea votes against Bougainville independence.

## Files

- `entry.png` — the front page as judged (1024×1024 PNG).
- `index.html` — the same front page as a web page.
- `draw_frontpage.py` — the Pillow script that draws `entry.png`.
- `main.py` — the entry program: copies `entry.png` to `/output/entry.png` (stdlib only, no network).

## Run

```sh
python3 draw_frontpage.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
