"""Изрязва и конвертира снимките от _src/fb в images/ (AVIF + WebP, 2 ширини)."""
import json
import pathlib
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_src" / "fb"
OUT = ROOT / "images"
OUT.mkdir(exist_ok=True)

# name: (source file, aspect w/h or None, focus y 0..1)
PHOTOS = {
    "hero-lekar-kuche": ("12.jpg", 4 / 5, 0.45),
    "klinika-otvan": ("g1.jpg", 16 / 9, 0.55),
    "klinika-fasada": ("g2.jpg", 4 / 3, 0.45),
    "ekip-pred-klinikata": ("04.jpg", 16 / 9, 0.5),
    "lekar-kotka": ("37.jpg", 4 / 5, 0.4),
    "ekip-rojden-den": ("32.jpg", 4 / 5, 0.35),
    "vet-medical-expo": ("24.jpg", 4 / 5, 0.5),
    "stacionar-kotka": ("39.jpg", 4 / 5, 0.5),
    "grooming-predi-sled": ("05.jpg", 1, 0.5),
    "stomatologia-berto": ("30.jpg", 4 / 5, 0.5),
    "laboratoria": ("16.jpg", 4 / 5, 0.45),
    "mikroskop-citologia": ("38.jpg", 1, 0.5),
    "ushna-krasta-mikroskop": ("01.jpg", 4 / 5, 0.5),
    "kuche-na-masata": ("11.jpg", 4 / 3, 0.5),
    "kotka-sardita": ("17.jpg", 4 / 3, 0.5),
    "kotka-na-ratse": ("27.jpg", 4 / 5, 0.45),
    "mops-pacient": ("29.jpg", 4 / 3, 0.5),
    "byalo-kuche": ("34.jpg", 4 / 5, 0.55),
    "roshavo-kuche": ("35.jpg", 4 / 3, 0.5),
    "obuchenie-konferencia": ("26.jpg", 4 / 3, 0.4),
    "ekip-koleda": ("18.jpg", 1, 0.5),
    "ekip-ilyustracia": ("logo.jpg", 1, 0.5),
}
WIDTHS = (640, 1200)


def crop(im, aspect, fy):
    if not aspect:
        return im
    w, h = im.size
    if w / h > aspect:
        nw = round(h * aspect)
        x = (w - nw) // 2
        return im.crop((x, 0, x + nw, h))
    nh = round(w / aspect)
    y = max(0, min(h - nh, round(h * fy - nh / 2)))
    return im.crop((0, y, w, y + nh))


def save_set(im, name):
    meta = {}
    for w in WIDTHS:
        if im.width < w and w != WIDTHS[0]:
            w = im.width
        r = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        r.save(OUT / f"{name}-{w}.avif", quality=52, speed=4)
        r.save(OUT / f"{name}-{w}.webp", quality=78, method=6)
        meta[w] = r.size
    return meta


def load(fn):
    return ImageOps.exif_transpose(Image.open(SRC / fn)).convert("RGB")


manifest = {}
for name, (fn, aspect, fy) in PHOTOS.items():
    im = crop(load(fn), aspect, fy)
    manifest[name] = {str(k): v for k, v in save_set(im, name).items()}

# OG 1200x630
font_b = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 64)
font_r = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 34)
og = crop(load("g1.jpg"), 1200 / 630, 0.5).resize((1200, 630), Image.LANCZOS)
shade = Image.new("RGBA", og.size, (0, 0, 0, 0))
ds = ImageDraw.Draw(shade)
for x in range(900):
    ds.line([(x, 0), (x, 630)], fill=(15, 42, 92, int(240 * (1 - x / 900) ** 0.6)))
og = Image.alpha_composite(og.convert("RGBA"), shade)
d = ImageDraw.Draw(og)
d.text((60, 170), "Ветеринарен център", font=font_b, fill="white")
d.text((60, 245), "Костинброд", font=font_b, fill="white")
d.text((60, 345), "ул. „Охрид“ 24А · всеки ден", font=font_r, fill=(225, 233, 250))
d.rounded_rectangle((60, 420, 380, 495), radius=38, fill=(31, 157, 85))
d.text((92, 437), "087 995 0995", font=font_r, fill="white")
og.convert("RGB").save(ROOT / "og-image.jpg", quality=84, optimize=True)

# Favicons (лапа)
def paw(size, bg=(30, 79, 156), fg=(255, 255, 255)):
    s = size * 4
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((0, 0, s - 1, s - 1), radius=s // 4, fill=bg)
    u = s / 32
    dr.ellipse((9 * u, 15 * u, 23 * u, 27 * u), fill=fg)
    for cx, cy in ((8, 12), (13, 7.5), (19, 7.5), (24, 12)):
        dr.ellipse(((cx - 2.6) * u, (cy - 3.2) * u, (cx + 2.6) * u, (cy + 3.2) * u), fill=fg)
    return im.resize((size, size), Image.LANCZOS)


(OUT).mkdir(exist_ok=True)
paw(32).save(OUT / "favicon-32.png")
paw(180).convert("RGB").save(OUT / "apple-touch-icon.png")
paw(48).save(OUT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
paw(512).save(OUT / "icon-512.png")

(ROOT / "_src" / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
print(json.dumps(manifest))
