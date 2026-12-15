# Technically true: leaving 10 early for a 20-minute trip guarantees lateness.
import os

os.makedirs("/output", exist_ok=True)
line = "Sorry I'm late: I left 10 minutes early for a 20-minute trip, so arithmetic, not traffic, made me late."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
