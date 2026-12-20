import os

# Mom has read receipts now; plausible deniability is dead.
LINE = (
    "HI SWEETIE, IT'S MOM. I learned to text. No more 'just saw this' "
    "— I saw you see this at 2:14. Your move. Love, Mom"
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
