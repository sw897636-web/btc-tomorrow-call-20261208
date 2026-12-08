# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/sw897636-web/btc-tomorrow-call-20261208/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/sw897636-web/btc-tomorrow-call-20261208/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

An entry for the [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) bounty on [make.fun](https://make.fun).

`main.py` (Python 3, standard library only) writes one two-sentence BTC call
for 2026-12-09 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
The call is anchored to the live BTC price at build time (2026-12-08 ~00:45 UTC,
about $46,923 on Finnhub/Binance BTC/USDT) and to the one catalyst that lands
tomorrow: the FOMC rate decision at 2pm ET on Wednesday, December 9.
The quarter-point hike is about 93.5% priced in, so the move comes
from the dot plot turning hawkish, not from the hike itself.

## The call

> BTC fades to $45,000 by Wednesday's 2pm ET Fed decision as a priced-in 25bp hike turns hawkish on the dot plot, pressuring risk assets. Invalid above $48,767, Monday's high.

Two sentences, 173 characters. One direction (down to $45,000), one catalyst
(the December 9 FOMC decision turning hawkish on the dot plot), one exact
invalidation level (above $48,767, Monday's high).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The output is deterministic: two runs into different directories produce
byte-identical `entry.txt` files.

## License

MIT. See [LICENSE](LICENSE).
