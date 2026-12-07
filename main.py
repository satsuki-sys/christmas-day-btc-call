"""Christmas Day Bitcoin Call entry.

Writes one short English Bitcoin outlook ending with a Christmas Day 2026
price call to /output/entry.txt. No network access in the sandbox: the
price and reasoning below were fixed at build time from live market data
on 7 December 2026.
"""

import os

ENTRY = (
    "Bitcoin trades near $46,900 on 7 December, up 7% from its $40,833 "
    "low on 5 December, 21% below the $59,000 of 2 December. The crash "
    "came from fears that AI advances threaten Bitcoin's encryption, plus "
    "spot ETF outflows; the rebound is short covering, not a reversal. "
    "Three drivers matter into Christmas: ETF flows, which decide if the "
    "drawdown continues; the April 2024 halving, which cut new supply to "
    "about 450 BTC a day; and the Fed's December meeting, the year's last "
    "big macro event. Funding rates have reset from November's overheated "
    "levels. Base case: panic fades, ETF selling slows, BTC grinds back "
    "toward $59,000. Christmas Day 2026 call: $52,000, range "
    "$42,000-$58,000, confidence 55%. Wrong if ETF outflows resume at "
    "November pace, or a quantum break of ECDSA is shown before Christmas."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
