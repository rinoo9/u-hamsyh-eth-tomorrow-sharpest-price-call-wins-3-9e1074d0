#!/usr/bin/env python3
"""ETH Tomorrow price call — round 3 (final).

Writes one sharp price call for 7 December 2026 to /output/entry.txt.
Fresh data, checked 6 Dec 2026 ~16:40 WIB: ETH bounced to ~$1,395 after
the 5 Dec capitulation wick to $1,243 flushed leveraged longs; price
reclaimed $1,330 and is already +5% off the low, funding has reset while
spot buyers defend the $1,312 pivot. The r2 call of $1,340 is already
below the current price, so this round raises the target to $1,460.
Stdlib only — no third-party packages.
"""

import os

ENTRY = (
    "ETH $1,460 tomorrow: the $1,243 capitulation wick flushed the "
    "leverage, price reclaimed $1,330 and is already +5% off the low, "
    "funding reset while spot buyers defend the $1,312 pivot. "
    "Invalid on a daily close below $1,300."
)


def main():
    # Guard: a price call must be a real one-liner, never empty or bloated.
    assert 1 <= len(ENTRY) <= 300, f"entry length {len(ENTRY)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
