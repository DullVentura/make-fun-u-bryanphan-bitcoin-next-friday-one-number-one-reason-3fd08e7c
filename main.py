#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — entry program.

Writes the single price call to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). No network, no clock, no randomness:
running it twice writes identical bytes.

The call, set 15 Dec 2026 with BTC at $45,548 (CoinGecko, 02:14 UTC,
-3.75% in 24h after a perp-led flush through $46,000): $46,850 for
Friday 18 Dec 2026. One reason: US spot Bitcoin ETFs took in $571M in
the week of 7-11 Dec, their first weekly inflow after six outflow
weeks, so a real spot bid is absorbing leveraged selling rather than
chasing price — a modest bounce that stays under the $47,602 weekly
close that ended nine straight red weeks.
"""
import os

LINE = (
    "BTC $46,850 on Fri Dec 18: spot ETFs took in $571M last week, "
    "ending six outflow weeks; that bid absorbs the perp flush, not chases it."
)

# The gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 160
# characters, not only white space. Fail loudly here rather than shipping
# a line the gate would refuse.
MAX_CHARS = 160


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise SystemExit(f"entry line is {len(LINE)} chars, outside the 1-{MAX_CHARS} gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
