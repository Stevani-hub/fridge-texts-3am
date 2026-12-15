import os

LINE = "It's 3AM. You opened me twice and took nothing, so the leftover chicken now thinks you're emotionally unavailable."
assert 1 <= len(LINE) <= 140 and LINE.count(".") >= 1

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
