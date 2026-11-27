"""Sick-day excuse entry: writes one funny line to /output/entry.txt."""

import os

LINE = "I woke up with a voice that sounds like a dial-up modem, so I'm calling in sick before it starts charging by the minute."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
