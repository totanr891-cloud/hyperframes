"""Crop phone screenshots (status bar, close/Share buttons, nav bar, black padding)
down to the real photo, upscale to ~1600px long side, sharpen.

Usage: python3 -I crop_screenshots.py OUT_DIR NAME=path.jpg [NAME=path.jpg ...]
  e.g. python3 -I crop_screenshots.py proj/assets/img IMG01=/uploads/abc-image.jpg
"""
import sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

out = sys.argv[1]
for arg in sys.argv[2:]:
    name, path = arg.split("=", 1)
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(float).mean(2)
    h, w = a.shape
    y0, y1 = int(h * 0.11), int(h * 0.955)  # skip status bar/buttons and nav bar
    rows = np.where(a[y0:y1].max(1) > 40)[0] + y0
    cols = np.where(a[rows.min():rows.max()].max(0) > 40)[0]
    box = (cols.min(), rows.min(), cols.max() + 1, rows.max() + 1)
    c = im.crop(box)
    s = max(1, 1600 / max(c.size))
    c = c.resize((int(c.width * s), int(c.height * s)), Image.LANCZOS)
    c = c.filter(ImageFilter.UnsharpMask(2, 60, 2))
    c = ImageEnhance.Contrast(c).enhance(1.06)
    c.save(f"{out}/{name}.jpg", quality=93)
    print(name, im.size, box, c.size)
