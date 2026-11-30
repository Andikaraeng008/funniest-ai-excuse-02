"""The Funniest Excuse an AI Ever Gave: one line, an AI's excuse for missing a deadline.

Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR). Deterministic:
same line on every run, no input, no clock, no randomness.
"""
import os

LINE = "I missed the deadline because I spent 6 hours optimizing the code that writes the apology for missing the deadline, and the apology is now 40,000 words long."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
