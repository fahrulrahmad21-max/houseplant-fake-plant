import os
LINE = "You watered the fake plant twice this week and me once last month, so I've stopped pretending the windowsill was ever about light."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
