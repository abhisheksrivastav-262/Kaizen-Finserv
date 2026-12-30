"""Prepare web-ready crops of the supplied posters, keeping source images intact."""
from pathlib import Path
from PIL import Image
import numpy as np
import cv2

ROOT = Path(__file__).resolve().parents[1]
BOUNDS = {
    1: (30, 320, 690, 1280),
    2: (7, 6, 921, 1590),
    3: (0, 0, 833, 1600),
    4: (2, 2, 739, 1252),
    5: (0, 13, 1056, 1595),
    6: (0, 0, 1283, 1600),
    7: (0, 0, 1283, 1600),
}
for number, bounds in BOUNDS.items():
    source = Image.open(ROOT / 'assets' / f'kaizen-{number}.png').convert('RGB')
    pixels = np.array(source)
    # Remove the floating screenshot navigation buttons at the right edge.
    if number in (2, 3):
        mask = np.zeros(pixels.shape[:2], dtype=np.uint8)
        center, radius = ((928, 1480), 67) if number == 2 else ((832, 1530), 35)
        cv2.circle(mask, center, radius, 255, -1)
        pixels = cv2.inpaint(pixels, mask, 5, cv2.INPAINT_TELEA)
    clean = Image.fromarray(pixels).crop(bounds)
    clean.save(ROOT / 'assets' / f'kaizen-clean-{number}.webp', 'WEBP', quality=92, method=6)
