[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/thanhvu261090/makefun-u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/thanhvu261090/makefun-u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow: Sharpest Price Call Wins

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4): one line calling where ETH trades tomorrow (10 December 2026).

## Entry

> ETH closes 10 December at $1,395 as November CPI prints above 0.0% month-on-month and rate-cut hopes fade, invalid above $1,467.

The call: ETH drifts down to a $1,395 daily close on 10 December. The catalyst is the November US CPI release (10 December, 08:30 ET, BLS schedule): consensus is about 0.0% month-on-month, so a print above that kills rate-cut hopes and pushes risk assets lower. The call is proven wrong if ETH trades above $1,467 — the 24-hour high and pivot level, which would break the bearish structure.

Price basis (checked 9 December 2026 ~08:20 +07): ETH ~$1,433, 24-hour range $1,406–$1,467, down ~14% over 7 days and trading below the $1,466 pivot.

## Run

```sh
python3 -P -s main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`) and prints it.
The program is stdlib-only (imports `os` only) and runs with no network access.
The entry is 128 characters, inside the 1–240 character gate.
