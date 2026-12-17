#!/usr/bin/env python3
# The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain —
# the umbrella was not lost: borrowed in 2019, it started a second family
# next door. Deadpan domestication, not a plea; no taxi / wind / ribs cliche.
# Gate check: 103 characters, under the 280 cap; one line, umbrella's own voice.
import os

LINE = "Your neighbour borrowed me in 2019. I have a wife and two kids there now. Please stop looking for me."
assert 1 <= len(LINE) <= 280, "entry must be 1-280 chars"
assert "\n" not in LINE, "entry must be one line"
assert "borrowed" in LINE and "2019" in LINE, "entry must keep its concrete borrowed-in-2019 detail"
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
