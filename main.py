import os

# Entry for "One Line: The Moon's Review of Earth" (max 140 chars).
LINE = "Four stars: you turned my tides into poetry and my borrowed light into streetlamps, then complained I keep you awake."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
