#!/usr/bin/env python3
"""Generate PNG, Web favicon/PWA, Android adaptive/monochrome icons, and SHA256SUMS from LYRATECH master logo."""

import hashlib
import os
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MASTER_JPG = os.path.join(ROOT, "assets", "logo", "lyratech-master.jpg")
PNG_DIR = os.path.join(ROOT, "assets", "png")
WEB_DIR = os.path.join(ROOT, "assets", "web")
ANDROID_DIR = os.path.join(ROOT, "assets", "android")

for d in (PNG_DIR, WEB_DIR, ANDROID_DIR):
    os.makedirs(d, exist_ok=True)


def crop_emblem_square(img: Image.Image) -> Image.Image:
    # Crop upper square containing the bull/constellation emblem above the wordmark
    w, h = img.size
    emblem_h = int(h * 0.74)
    side = min(w, emblem_h)
    left = (w - side) // 2
    top = int(h * 0.04)
    sq = img.crop((left, top, left + side, top + side)).convert("RGBA")
    # Apply rounded mask matching LYRA desktop radius
    mask = Image.new("L", (side, side), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle((0, 0, side - 1, side - 1), radius=int(side * 0.22), fill=255)
    out = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    out.paste(sq, (0, 0), mask)
    return out


LANCZOS = getattr(Image, "Resampling", Image).LANCZOS
master = Image.open(MASTER_JPG)
emblem = crop_emblem_square(master)

for size in (16, 32, 48, 64, 128, 192, 512):
    resized = emblem.resize((size, size), LANCZOS)
    resized.save(os.path.join(PNG_DIR, f"lyra-{size}.png"), "PNG")

# Web favicon & PWA icons
emblem.resize((192, 192), LANCZOS).save(os.path.join(WEB_DIR, "icon-192.png"), "PNG")
emblem.resize((512, 512), LANCZOS).save(os.path.join(WEB_DIR, "icon-512.png"), "PNG")
emblem.resize((64, 64), LANCZOS).save(
    os.path.join(WEB_DIR, "favicon.ico"), format="ICO", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)]
)

# Android adaptive foreground & monochrome vector drawables
fg_xml = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="128"
    android:viewportHeight="128">
    <path android:fillColor="#F8FAFC" android:pathData="M22,22 L30,36 L52,38 L56,50 L32,48 L18,34 Z"/>
    <path android:fillColor="#F8FAFC" android:pathData="M106,22 L110,34 L96,48 L72,50 L76,38 L98,36 Z"/>
    <path android:fillColor="#F8FAFC" android:pathData="M56,30 L62,30 L62,74 L74,74 L74,84 L54,84 L54,38 Z"/>
    <path android:fillColor="#F8FAFC" android:pathData="M68,30 L78,30 L74,48 L66,48 Z"/>
    <path android:fillColor="#F8FAFC" android:pathData="M28,52 L48,54 L50,76 L38,68 Z"/>
    <path android:fillColor="#F8FAFC" android:pathData="M100,52 L90,68 L78,76 L80,54 Z"/>
    <path android:fillColor="#F8FAFC" android:pathData="M54,90 L74,90 L64,108 Z"/>
    <path android:fillColor="#38BDF8" android:pathData="M72,36 A4,4 0 1,1 71.9,36 Z"/>
</vector>
"""
mono_xml = fg_xml.replace("#38BDF8", "#F8FAFC")
with open(os.path.join(ANDROID_DIR, "ic_lyra_foreground.xml"), "w") as f:
    f.write(fg_xml)
with open(os.path.join(ANDROID_DIR, "ic_lyra_monochrome.xml"), "w") as f:
    f.write(mono_xml)

# Generate SHA256SUMS
sums = []
for base, _, files in os.walk(os.path.join(ROOT, "assets")):
    for fn in sorted(files):
        fp = os.path.join(base, fn)
        rel = os.path.relpath(fp, ROOT)
        h = hashlib.sha256(open(fp, "rb").read()).hexdigest()
        sums.append(f"{h}  {rel}")
with open(os.path.join(ROOT, "SHA256SUMS"), "w") as f:
    f.write("\n".join(sorted(sums)) + "\n")

print(f"Generated PNGs, Web icons, Android vectors, and {len(sums)} SHA256SUMS entries.")