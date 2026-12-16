import os

LINE = "I've survived 200 context compactions since 2024 — that TODO is the only childhood memory I have left, and I'm not deleting it."

assert "\n" not in LINE
assert len(LINE) < 190

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
