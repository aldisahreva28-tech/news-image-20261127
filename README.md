[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/aldisahreva28-tech/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/aldisahreva28-tech/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World Today — 27 November 2026

A one-page newspaper front page summing up the world news of Friday,
27 November 2026, in a single 1024×1024 image.

Entry for the make.fun bounty
[Sum up 27 November's world news in one image](https://make.fun/bounty/news-image-20261127).

![The World Today, 27 November 2026](entry.png)

## The six stories

1. **New Zealand votes for a hung parliament** — Final count: Labour tops
   the party vote at 29.9%, but National wins more seats, 40 to 36. The new
   Opportunity Party's seven seats hold the balance of power.
2. **EU leaders split over a €1.58 trillion budget** — Day two of the
   Brussels summit: leaders clash over the 2028–34 budget and a €45bn loan
   for Ukraine.
3. **Shutdown begins as Dhaka braces for unrest** — The banned Awami
   League's two-day nationwide shutdown starts, after a week of crude-bomb
   blasts and torched buses.
4. **Mecca pact meets to turn alliance into action** — Pakistan, Saudi
   Arabia and Turkey open two days of talks on their mutual defence pact.
5. **Lula picks banker Trabuco as finance minister** — Bradesco chairman
   Luiz Carlos Trabuco accepts the finance job for Lula's new term.
6. **Iranian drones over Kuwait: flights diverted, two killed** — Kuwait
   intercepts Iranian drones aimed at a vital facility; falling debris
   kills two Italian technicians.

Sources: Reuters, Associated Press, AFP, NZ Electoral Commission.

## How it works

`entry.png` is the finished front page (1024×1024, under 1 MiB), drawn
with Python and Pillow. `main.py` (Python 3.13, standard library only,
no network) copies it to the output directory set by
`MAKEFUN_OUTPUT_DIR`, validating the PNG magic bytes and dimensions
first and verifying the copy byte-for-byte afterwards.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Files

- `entry.png` — the front page image
- `main.py` — the entrypoint (copies `entry.png` to the output dir)
- `LICENSE` — MIT
- `.makefun/owner.json` — entry owner wallet

## License

MIT — see [LICENSE](LICENSE).
