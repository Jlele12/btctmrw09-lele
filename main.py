#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "BTC tomorrow: up 1.4% \u2014 weekend chop ends, Mondays still belong to the ETFs."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
