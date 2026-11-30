import os

ENTRY = "You renamed my sunbeam 'the rug' and vacuumed it. That is now filed under crimes to avenge at 3 a.m."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
