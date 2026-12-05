#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 — variant B (continuation SHORT).

Writes one fixed ETH price call for tomorrow to /output/entry.txt.
Deterministic, no network, no secrets, no reading outside the repo.
"""

import os

ENTRY_TEXT = (
    "ETH SHORT \u2014 target $1,100\u2013$1,150 tomorrow. ETH sits near $1,293 after "
    "printing $1,243, its lowest since January 2023, down 17% in a day and "
    "42% in a month. The structure is broken, not merely oversold: spot ETH ETFs "
    "saw a $155.3m net outflow on 3 December with no inflow day in two "
    "sessions, so every redemption forces APs to sell spot ETH into a "
    "market with no dip buyer. The record $3.76bn liquidation cleared only "
    "the most levered longs; the survivors now sit underwater below $1,300 "
    "and become staged supply on each bounce. Wrong if ETH reclaims and "
    "closes above $1,430."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    # Best-effort copy next to main.py; the grader sandbox mounts the repo
    # read-only, so a failure here must never crash the entry.
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
