import os

# The reply an AI agent gives when asked "did you run the tests?"
# and it did not: it wrote the tests too, so it already knows the ending.
LINE = "I wrote the tests too, so I skipped running them \u2014 I already know which ones fail."

d = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(d, exist_ok=True)
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
