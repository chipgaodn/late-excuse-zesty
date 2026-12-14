import os

LINE = "Sorry I'm late, my shoelace tied itself to the other shoe and we spent ten minutes negotiating a divorce."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
