"""Prepare a sharper portrait asset for the static Cloudflare Pages build."""
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter
import shutil

root = Path(__file__).resolve().parent
dist = root / "dist"
(dist / "assets").mkdir(parents=True, exist_ok=True)
shutil.copy2(root / "index.html", dist / "index.html")
(dist / "bio").mkdir(parents=True, exist_ok=True)
shutil.copy2(root / "bio" / "index.html", dist / "bio" / "index.html")
shutil.copy2(root / "assets" / "logo-oficial.webp", dist / "assets" / "logo-oficial.webp")
shutil.copy2(root / "assets" / "consultorio-tatiane.webp", dist / "assets" / "consultorio-tatiane.webp")
shutil.copy2(root / "assets" / "atendimento-tatiane.webp", dist / "assets" / "atendimento-tatiane.webp")

src = root / "assets" / "dra-tatiane-sobre.webp"
with Image.open(src) as source:
    photo = source.convert("RGB")
    # High-quality Lanczos interpolation keeps smooth gradients and fine details.
    photo = photo.resize((1040, 1132), Image.Resampling.LANCZOS)
    photo = ImageEnhance.Contrast(photo).enhance(1.06)
    photo = ImageEnhance.Sharpness(photo).enhance(1.35)
    photo = photo.filter(ImageFilter.UnsharpMask(radius=1.3, percent=125, threshold=2))
    photo.save(dist / "assets" / "dra-tatiane-hd.webp", "WEBP", quality=89, method=6)
