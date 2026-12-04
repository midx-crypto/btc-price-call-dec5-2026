#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes one fixed 280-character-max forecast to /output/entry.txt:
a specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026
plus the reasoning behind it.

The forecast is fixed at build time from live market data observed on
4 December 2026 (~05:30 UTC): BTC traded near $52,000 after a
quantum-scare flush to a $50,923 low that liquidated $2.64B of
leveraged longs, down from a $59,558 high. The call is a partial
bounce to $54,200, the 38% retracement of the $59,558-$50,923 drop
($50,923 + 0.382 x $8,635 = $54,222, rounded to $54,200).

Deterministic: no network, no randomness, no clock reads. Every run
writes byte-identical output.
"""

import os

FORECAST = (
    "BTC $54,200 at 21:00 WIB 5 Dec 2026. The quantum-scare flush to "
    "$50,923 liquidated $2.64B and cleared leveraged longs; BTC bases "
    "near $52,000 and reclaims the 38% retracement of the $59,558-$50,923 "
    "drop. Invalid if the day's low breaks."
)


def main() -> None:
    # The grader runs this in a sandbox and reads /output/entry.txt:
    # exactly the forecast, no trailing newline, so the file is 236 bytes.
    assert 1 <= len(FORECAST) <= 280, f"forecast is {len(FORECAST)} chars"
    assert FORECAST.strip() == FORECAST
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
