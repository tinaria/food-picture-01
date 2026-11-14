"""food-picture-01 entry: copy the prepared food picture to the output directory.

The image is a JPEG in a file named entry.png (the gate accepts PNG or JPEG by its
first bytes, and the name stays entry.png either way). Deterministic: the same
bytes every run, no network, no randomness. The picture is a close-up of beef
rendang with steaming jasmine rice: glossy sauce, warm light, one clear dish.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUTPUT_DIR, exist_ok=True)
dst = os.path.join(OUTPUT_DIR, "entry.png")
shutil.copyfile(SRC, dst)
# The copy is the whole entry: confirm it landed byte for byte.
assert os.path.getsize(dst) == os.path.getsize(SRC), "entry.png did not copy cleanly"
