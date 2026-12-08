#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins -- make.fun entry.

Writes one short Bitcoin price call for tomorrow to /output/entry.txt:
a concrete price target, the market thesis behind it, and an
invalidation level a reader can check. Pure standard library,
deterministic -- the call is fixed text, so two runs produce
byte-identical output.
"""

import os

CALL = (
    "BTC rallies to $50,000 tomorrow as the Fed delivers its fully-priced "
    "25bp hike at 19:00 UTC and traders buy the news, extending the "
    "rebound off the $40,833 crash low after a 31% drawdown; a daily "
    "close below $45,000 invalidates the call."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(CALL)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(CALL)))


if __name__ == "__main__":
    main()
