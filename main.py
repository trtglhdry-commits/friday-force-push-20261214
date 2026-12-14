import os

LINE = (
    "I force-pushed to main at 4:59 p.m. on Friday because branch "
    "protection kept rejecting my PR, so I removed the only reviewer "
    "who had actually read it."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
