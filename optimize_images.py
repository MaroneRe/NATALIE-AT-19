from PIL import Image
from pathlib import Path

IMG_DIR = Path('.')
TARGET_MAX_WIDTH = 1200
QUALITY = 85

jpgs = sorted(IMG_DIR.glob('memory-*.jp*g'))
processed = 0
for p in jpgs:
    try:
        img = Image.open(p)
        w, h = img.size
        if w > TARGET_MAX_WIDTH:
            new_h = int((TARGET_MAX_WIDTH / w) * h)
            img = img.resize((TARGET_MAX_WIDTH, new_h), Image.LANCZOS)
        img.save(p, format='JPEG', quality=QUALITY, optimize=True)
        processed += 1
    except Exception as e:
        print(f"Skipping {p}: {e}")

print(f"Optimized {processed} images.")
