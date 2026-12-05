[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/rinoo9/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/rinoo9/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

# ETH Tomorrow: Sharpest Price Call Wins $3

make.fun bounty entry: a short ETH price call for tomorrow — one price target, one causal thesis, one checkable invalidation level.

## Entry

> ETH: $1,340 tomorrow. The Dec 4-5 flush to $1,243 liquidated $3.76B of positions and 274,800 ETH of lending whales - forced selling is exhausted, not fresh conviction. With spot ETF outflows already priced in and perps funding reset, dip buyers defend the $1,243 low and shorts cover into $1,340. Invalid if ETH closes a day below $1,243: a new low means the liquidation cascade is still running.

Built for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0). ETH was trading near $1,303 at build time (6 Dec 2026 ~00:05 WIB), down ~16% in 24h after the Dec 4-5 flush to $1,243.

## Run

```sh
python3 main.py
```

Writes the forecast to `/output/entry.txt`. Deterministic: no network, no clock, no randomness — the same bytes on every run.
