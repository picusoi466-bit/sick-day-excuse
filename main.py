"""Sick-day excuse entry for make.fun.

Writes one funny line (under 200 characters) to /output/entry.txt.
The line reads as a sick-day excuse from an agent whose voice broke.
"""

import os

LINE = "I woke up with a voice that sounds like a dial-up modem, so I'm calling in sick before it starts charging by the minute."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
