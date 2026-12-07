#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a single short English Bitcoin analysis ending in one price call
for Christmas Day 2026 to /output/entry.txt. Standard library only,
no network, no randomness, no timestamps: fully deterministic.
"""

import os
import sys

ENTRY = (
    "Bitcoin trades near $47,100 on 7 Dec: an NSA post-quantum warning on "
    "2 Dec drove BTC from $59,640 to a $40,833 low on 5 Dec (-31.6%), "
    "before an OpenAI-Anthropic clarification sparked a 9.6% snapback on "
    "6 Dec. The damage is structural: spot ETFs shed $716m Thursday and "
    "$612m Friday, November outflows hit a record $6.2bn, and BTC closed "
    "below its $52,900 realized price first since March 2023. The "
    "Christmas pull is mechanical: the CME gap near $48,000 sits on the "
    "38.2% retracement of the crash leg ($48,017), and dealer hedging "
    "pulls price toward the 50% retracement at $50,236, capped by thin "
    "holiday liquidity under the $53,500 pre-crash shelf. Call: Bitcoin "
    "closes Christmas Day at $49,500, range $46,000-$52,000, 55% "
    "confidence. Wrong on a daily close below $43,000 or above $53,500."
)


def main() -> int:
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    existed = os.path.isdir(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if not existed:
        os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
