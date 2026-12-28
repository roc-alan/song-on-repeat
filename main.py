# Song on repeat entry.
import os

LINE = (
    "'Hallelujah' by Jeff Buckley, looped every night train home for a "
    "winter: I always rewind to 3:42, that cracked 'maybe there's a God "
    "above,' and let the carriage windows fog around it."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
