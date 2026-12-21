from pathlib import Path
from hashlib import md5
from PIL import Image, ImageOps

raw = Path("dataset/raw")
out = Path("dataset/images")
out.mkdir(parents=True, exist_ok=True)

for file in raw.iterdir():
    try:
        img = ImageOps.exif_transpose(Image.open(file)).convert("RGB")
    except Exception:
        print("Skipped:", file.name)
        continue
    # The name comes from the picture itself, so exact copies get saved only once
    name = md5(img.tobytes()).hexdigest()[:10]
    img.save(out / f"label_{name}.jpg", quality=95)

print("Images ready:", len(list(out.glob("*.jpg"))))