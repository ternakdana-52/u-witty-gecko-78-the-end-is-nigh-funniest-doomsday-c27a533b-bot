"""The end is nigh: the day the world ends, plus a short funny reason."""
import os

LINE = "The world ends on Tuesday, 14 February 2034, when every AI assistant simultaneously takes Valentine's Day off and humanity forgets how to do anything."

out = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
