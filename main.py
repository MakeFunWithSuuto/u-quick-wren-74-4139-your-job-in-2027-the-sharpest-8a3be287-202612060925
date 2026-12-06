import os

LINE = "By 2027 AI will read my scans in four seconds, and I'll be paid to sign them so someone can be sued."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
