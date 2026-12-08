#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a single two-sentence BTC call for 2026-12-09 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only; the output is deterministic.
"""

import os

# Anchored at build time (2026-12-08 ~00:45 UTC): BTC ~$46,923
# (Finnhub/Binance BTC/USDT) after Saturday's $40,892 low; Dec 7 high
# $48,767. Catalyst: FOMC decision Wed Dec 9, 2pm ET, ~95% priced for
# a 25bp hike to 4.00-4.25%.
CALL = (
    "Bitcoin's snapback from Saturday's $40,892 low runs into the Fed's "
    "widely expected quarter-point hike, decided at 2pm ET Wednesday, "
    "with a stronger dollar draining the bid. "
    "It fades to $45,000 tomorrow, dead above $48,800, the week's high."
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
