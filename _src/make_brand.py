"""Изрязва логото от Facebook скрийншот → logo / favicon / OG."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(r"C:\Users\lind_\.cursor\projects\c-repos\assets\image-c9547a6e-c379-4e85-b446-d80b08a2b1ed.png")
OUT = ROOT / "images"
OUT.mkdir(exist_ok=True)

BRAND = (30, 79, 156)  # #1e4f9c
CROP = (248, 95, 710, 522)


def white_to_alpha(im: Image.Image, thr: int = 238) -> Image.Image:
    im = im.convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if r >= thr and g >= thr and b >= thr:
                px[x, y] = (255, 255, 255, 0)
            else:
                m = min(r, g, b)
                if m > 200:
                    alpha = max(0, min(255, int((255 - m) * 4)))
                    px[x, y] = (r, g, b, alpha)
    return im


def scrub_ui(im: Image.Image) -> Image.Image:
    im = im.convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a < 8:
                continue
            if r < 55 and g < 55 and b < 55:
                px[x, y] = (255, 255, 255, 0)
            elif abs(r - g) < 12 and abs(g - b) < 12 and r < 170 and max(r, g, b) - min(r, g, b) < 18:
                if not (r < b and b > 140):
                    px[x, y] = (255, 255, 255, 0)
    return im


def drop_edge_lines(im: Image.Image, max_col: int = 14) -> Image.Image:
    """Маха тънки вертикални FB линии по десния/левия ръб."""
    im = im.convert("RGBA")
    a = im.split()[3]
    w, h = im.size
    # колони отдясно с малко пиксели = линия/шум
    cut_r = w
    for x in range(w - 1, max(0, w - 40), -1):
        col = [a.getpixel((x, y)) for y in range(h)]
        ink = sum(1 for v in col if v > 40)
        if ink <= max_col or ink < h * 0.08:
            cut_r = x
        else:
            break
    cut_l = 0
    for x in range(0, min(40, w)):
        col = [a.getpixel((x, y)) for y in range(h)]
        ink = sum(1 for v in col if v > 40)
        if ink <= max_col or ink < h * 0.08:
            cut_l = x + 1
        else:
            break
    if cut_l >= cut_r:
        return im
    return im.crop((cut_l, 0, cut_r, h))


def trim(im: Image.Image, pad: int = 10) -> Image.Image:
    bbox = im.getbbox()
    if not bbox:
        return im
    x0, y0, x1, y1 = bbox
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))


def recolor(im: Image.Image, rgb=BRAND) -> Image.Image:
    im = im.convert("RGBA")
    out = Image.new("RGBA", im.size, rgb + (255,))
    out.putalpha(im.split()[3])
    return out


def thicken(im: Image.Image, passes: int = 1) -> Image.Image:
    a = im.split()[3]
    for _ in range(passes):
        a = a.filter(ImageFilter.MaxFilter(3))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    solid = Image.new("RGBA", im.size, (255, 255, 255, 255))
    out.paste(solid, (0, 0), a)
    return out


def contain(im: Image.Image, size: tuple[int, int]) -> Image.Image:
    canvas = Image.new("RGBA", size, (0, 0, 0, 0))
    fitted = ImageOps.contain(im, size)
    canvas.paste(fitted, ((size[0] - fitted.width) // 2, (size[1] - fitted.height) // 2), fitted)
    return canvas


def main():
    src = Image.open(SRC)
    raw = src.crop(CROP)
    logo = trim(drop_edge_lines(scrub_ui(white_to_alpha(raw, thr=240))), pad=4)
    logo.save(ROOT / "_src" / "logo-cropped.png")

    brand = recolor(logo, BRAND)
    brand.save(ROOT / "_src" / "logo-brand.png")
    white = recolor(logo, (255, 255, 255))
    white.save(ROOT / "_src" / "logo-white.png")

    for w in (200, 320, 640, 960):
        h = max(1, round(brand.height * w / brand.width))
        r = brand.resize((w, h), Image.LANCZOS)
        r.save(OUT / f"logo-{w}.png")
        r.save(OUT / f"logo-{w}.webp", quality=92, method=6)

    rw = white.resize((640, max(1, round(white.height * 640 / white.width))), Image.LANCZOS)
    rw.save(OUT / "logo-white-640.png")
    rw.save(OUT / "logo-white-640.webp", quality=92, method=6)

    # mark = само котка+куче, без UI линия
    mark = trim(drop_edge_lines(logo.crop((0, 0, logo.width, int(logo.height * 0.34)))), pad=2)
    mark_b = recolor(mark, BRAND)
    mark_b.save(ROOT / "_src" / "logo-mark.png")
    for w in (80, 160, 320):
        h = max(1, round(mark_b.height * w / mark_b.width))
        m = mark_b.resize((w, h), Image.LANCZOS)
        m.save(OUT / f"logo-mark-{w}.png")
        m.save(OUT / f"logo-mark-{w}.webp", quality=92, method=6)

    # favicons
    for size, name in ((16, None), (32, "favicon-32.png"), (48, None), (180, "apple-touch-icon.png"), (512, "icon-512.png")):
        tile = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(tile)
        d.rounded_rectangle((0, 0, size - 1, size - 1), radius=max(2, size // 5), fill=BRAND)
        src_m = thicken(recolor(mark, (255, 255, 255)), passes=3 if size <= 32 else 2)
        inner = int(size * (0.82 if size <= 48 else 0.74))
        m = contain(src_m, (inner, inner))
        tile.paste(m, ((size - m.width) // 2, (size - m.height) // 2), m)
        if name == "apple-touch-icon.png":
            tile.convert("RGB").save(OUT / name)
        elif name:
            tile.save(OUT / name)
        if size == 16:
            ico16 = tile.convert("RGBA")
        elif size == 32:
            ico32 = tile.convert("RGBA")
        elif size == 48:
            ico48 = tile.convert("RGBA")
    ico16.save(OUT / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)], append_images=[ico32, ico48])

    (ROOT / "favicon.svg").write_text(
        '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
  <rect width="32" height="32" rx="8" fill="#1e4f9c"/>
  <g fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
    <path d="M6.8 20.5c.3-3.4 2-6.5 4.4-7.4 1.1-.4 1.3 1.1 2.1 1.5.9.5 2-.6 2.2-1.7.3-1.5-.5-3.2-1.7-3.6-2.1-.7-4.4 1.3-5.6 4-.8 1.8-1.2 3.8-1 5.9.1 1.1 1.1 2.1 2.2 2.1"/>
    <path d="M17.2 11c.4-1.4 1.6-2.5 2.9-2.7 1.7-.3 3.3 1 4.1 2.5.9 1.7 1.1 3.9.8 6-.2 1.3-1.3 2.3-2.7 2.3-1.1 0-2.1-.7-2.7-1.6-.8-1.3-1.3-3.3-1.1-5 .1-.6.4-1.1.7-1.5z"/>
  </g>
</svg>
''',
        encoding="utf-8",
    )

    # OG 1200x630 — пълно бяло лого върху син панел
    W, H = 1200, 630
    og = Image.new("RGBA", (W, H), (248, 249, 252, 255))
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for x in range(540):
        od.line([(x, 0), (x, H)], fill=(30, 79, 156, int(245 * (1 - x / 540) ** 0.55)))
    od.ellipse((920, -140, 1320, 260), fill=(106, 74, 168, 36))
    od.ellipse((-100, 420, 260, 780), fill=(29, 143, 78, 28))
    og = Image.alpha_composite(og, overlay)

    panel = contain(white, (400, 540))
    og.paste(panel, (70, (H - panel.height) // 2), panel)

    try:
        font_b = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 52)
        font_r = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 28)
    except OSError:
        font_b = font_r = ImageFont.load_default()
    d = ImageDraw.Draw(og)
    d.text((560, 175), "Ветеринарен център", font=font_b, fill=(24, 32, 48, 255))
    d.text((560, 238), "Костинброд", font=font_b, fill=(24, 32, 48, 255))
    d.text((560, 320), "ул. „Охрид“ 24А · всеки ден", font=font_r, fill=(85, 96, 116, 255))
    d.rounded_rectangle((560, 400, 900, 478), radius=38, fill=(29, 143, 78, 255))
    d.text((595, 420), "087 995 0995", font=font_r, fill=(255, 255, 255, 255))
    og.convert("RGB").save(ROOT / "og-image.jpg", quality=90, optimize=True)

    print("logo", brand.size)
    print("mark", mark_b.size)
    print("og", (ROOT / "og-image.jpg").stat().st_size)
    print("ok")


if __name__ == "__main__":
    main()
