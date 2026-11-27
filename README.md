# The World in One Day — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/wr-xie01/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/wr-xie01/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A broadsheet front page that sums up Friday 27 November 2026 in a
single 1024×1024 image. Every story on the page happened or was first
reported on 27 November 2026.

## The six stories

1. **WELLINGTON — Hung parliament in New Zealand.** Luxon's coalition
   falls one seat short at 65 of 130. Opportunity's seven seats hold
   the balance.
2. **GAZA — Israel orders new Gaza evacuations.** Troops order
   Gaza City's Tuffah district to flee, and strikes hit Jabalia camp
   and Remal, leaving casualties.
3. **SAN JOSÉ — Costa Rica bars UN rights expert.** Costa Rica denies
   entry to UN rapporteur Francesca Albanese over alleged "terrorist
   links". She was due an honorary doctorate.
4. **CANBERRA — Australia sanctions two over IRGC attacks.** Canberra
   imposes terror-finance sanctions on two men accused of antisemitic
   arson for Iran's Revolutionary Guard.
5. **TAIZ — Nine civilians hurt in Taiz shelling.** Houthi shelling and
   sniper fire hit homes in Taiz city and nearby villages, wounding nine
   civilians, among them four children.
6. **HORMUZ — Iran MP vows to break US blockade.** Tehran says it has
   "full control" of the Strait of Hormuz and will break the US naval
   blockade, as Gulf shipping stays disrupted.

## How it is built

`generate_image.py` draws the front page with PIL (masthead, date
band, a full-width lead story, a two-by-two grid, a wide closing
strip, footer) and writes `entry.png`. `main.py` copies `entry.png`
to `$MAKEFUN_OUTPUT_DIR` (default `/output`), checking the 1 MiB
size limit and the 1024×1024 limit first. Both runs write the same
bytes.

Run it:

```sh
python3 generate_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
