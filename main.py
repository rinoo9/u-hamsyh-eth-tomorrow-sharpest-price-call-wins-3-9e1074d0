"""ETH Tomorrow — round 2 entry.

One sharp ETH price call for tomorrow (Dec 7), written as a single
line: the price, the reasoning, then the invalidation. Pure stdlib.
"""

import os

ENTRY = "ETH: $1,340 tomorrow. The Dec 4-5 flush to $1,243 liquidated $3.76B and 274,800 ETH of lending whales — the forced sellers are out, so the next move needs new sellers and there are none. Funding reset, shorts cover into $1,340. Invalid on a daily close below $1,243."

MAX_CHARS = 280
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(line), MAX_CHARS))
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(OUT_PATH, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != line:
        raise ValueError("written entry does not match the call")
    print("verified: written entry matches (%d characters)" % len(saved))
    print("wrote %d characters to %s" % (len(line), OUT_PATH))


if __name__ == "__main__":
    main()
