#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a single two-sentence BTC call for 2026-12-09 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only; the output is deterministic.
"""

import os

# Anchored at build time (2026-12-08 ~00:45 UTC): BTC ~$46,923
# (Finnhub/Binance BTC/USDT) after Saturday's $40,892 low; Monday
# Dec 7 high $48,766.96, rounded to $48,767. Catalyst: FOMC decision
# Wed Dec 9, 2pm ET; the 25bp hike is ~93.5% priced in, so the move
# comes from a hawkish dot plot, not the hike itself. Invalidation:
# above $48,767, Monday's high.
CALL = (
    "BTC fades to $45,000 by Wednesday's 2pm ET Fed decision as a "
    "priced-in 25bp hike turns hawkish on the dot plot, pressuring "
    "risk assets. "
    "Invalid above $48,767, Monday's high."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(path)


if __name__ == "__main__":
    main()
