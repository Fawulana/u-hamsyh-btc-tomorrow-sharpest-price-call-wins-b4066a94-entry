[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Fawulana/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Fawulana/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

A small deterministic program (`main.py`, Python 3 stdlib only, fully
offline) that writes tomorrow's BTC call — one decisive direction, one key
catalyst, one exact invalidation level — to `entry.txt`.

The call: BTC pushes through $50,000 tomorrow as the Federal Reserve's
expected quarter-point cut and dovish projections keep unwinding the
post-quantum panic that drove it to $40,900; dead on a daily close below
$45,000.

## Run

```sh
python3 main.py
```

Writes `<MAKEFUN_OUTPUT_DIR or /output>/entry.txt`. The output is the same
byte-for-byte on every run. Exit code is 0 even if the output directory is
not writable.
