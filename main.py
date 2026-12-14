"""Entry for The Funniest One-Line Late Excuse (make.fun).

The entry is a single sentence of 105 characters, inside the 1-160
character gate. The punch word ("divorce") sits at the very end so
nothing dilutes it; see THINKING.md for the candidate analysis.
"""

import os

LINE = "Sorry I'm late, my shoelace tied itself to the other shoe and we spent ten minutes negotiating a divorce."
assert len(LINE) == 105 and LINE.count(".") == 1

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
