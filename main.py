LINE = "My AI assistant remembers everything except why I opened the fridge, so now we both stand there asking it for a summary."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
