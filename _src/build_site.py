"""Сглобява статичните HTML страници от _src/pages в корена на сайта."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ROOT / "_src" / "pages"
MANIFEST = json.loads((ROOT / "_src" / "manifest.json").read_text(encoding="utf-8"))
CSS_V = "20261130q"

# GitHub Pages project site (засега)
SITE = "https://vuichovanio1.github.io/vetkostinbrod"
BASE = "/vetkostinbrod"

ICON = {
    "phone": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
    "pin": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "clock": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
    "mail": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>',
    "fb": '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.5 1.6-1.5h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.1 1.5-4.1 4.2v2.3H7.4V14h2.8v8h3.3z"/></svg>',
    "star": '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></svg>',
    "alert": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/></svg>',
    "route": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m3 11 19-9-9 19-2-8-8-2z"/></svg>',
}

LOGO = ('<picture>'
        '<source type="image/webp" srcset="/images/logo-200.webp 200w, /images/logo-320.webp 320w" sizes="104px">'
        '<img class="brand-logo" src="/images/logo-200.png" width="104" height="95" alt="Ветеринарен център Костинброд" decoding="async">'
        '</picture>')

# Пътищата са root-absolute (/…); prefix_root_paths() добавя BASE накрая.
NAV = [
    ("index.html", "Начало", "/"),
    ("uslugi.html", "Услуги", "/uslugi.html"),
    ("za-nas.html", "За нас", "/za-nas.html"),
    ("galeria.html", "Галерия", "/galeria.html"),
    ("kontakti.html", "Контакти", "/kontakti.html"),
]

PHONE_HREF = "tel:+359879950995"
PHONE = "087 995 0995"
FB_URL = "https://www.facebook.com/Vet.Center.Kostinbrod/"
DIRECTIONS = "https://www.google.com/maps/dir/?api=1&amp;destination=42.8101337,23.2033323"


def header(current):
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if f == current else ""}>{label}</a>' for f, label, href in NAV
    )
    return f'''<a class="skip" href="#main">Към съдържанието</a>
<header class="top" id="top">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Ветеринарен център Костинброд – начало">{LOGO}</a>
    <nav class="nav" id="nav" aria-label="Основно меню">{links}<a class="nav-fb" href="{FB_URL}" rel="noopener" target="_blank">{ICON["fb"]}Следвай ни</a></nav>
    <a class="btn btn-fb btn-sm" href="{FB_URL}" rel="noopener" target="_blank">{ICON["fb"]}Следвай ни</a>
    <a class="btn btn-call btn-sm" href="{PHONE_HREF}">{ICON["phone"]}{PHONE}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav"><span class="sr-only">Меню</span><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg></button>
  </div>
</header>'''


def footer():
    return f'''<footer class="foot">
  <div class="wrap">
    <div>
      <h2>Ветеринарен център „Костинброд“</h2>
      <p>Ветеринарна клиника за кучета и котки в Костинброд. С грижа за тях – от 2022 г.</p>
      <p><a href="{FB_URL}" rel="noopener" target="_blank">Facebook</a> · <a href="https://maps.google.com/?cid=14799891721722510592" rel="noopener" target="_blank">Google Карти</a></p>
    </div>
    <div>
      <h2>Контакт</h2>
      <ul>
        <li><a href="{PHONE_HREF}">{PHONE}</a></li>
        <li><a href="mailto:vet.center.kostinbrod@abv.bg">vet.center.kostinbrod@abv.bg</a></li>
        <li>ул. „Охрид“ 24А, кв. Захари Зограф<br>2230 Костинброд</li>
      </ul>
    </div>
    <div>
      <h2>Работно време</h2>
      <ul>
        <li>Пон – Пет: 9:00 – 19:00</li>
        <li>Събота: 10:00 – 16:00</li>
        <li>Неделя: 10:00 – 14:00</li>
      </ul>
    </div>
    <div>
      <h2>Страници</h2>
      <ul>
        <li><a href="/uslugi.html">Ветеринарни услуги</a></li>
        <li><a href="/uslugi.html#alergichni-testove">Алергични тестове</a></li>
        <li><a href="/uslugi.html#grooming">Подстригване</a></li>
        <li><a href="/za-nas.html">За клиниката</a></li>
        <li><a href="/kontakti.html">Как да ни намерите</a></li>
      </ul>
    </div>
    <div class="copy"><span>© <span id="year">2026</span> Ветеринарен център „Костинброд“</span><span>Сайт: <a href="https://moverstudio.online/" rel="noopener" target="_blank">MOVER Studio</a></span></div>
  </div>
</footer>
<div class="callbar">
  <a class="btn btn-call" href="{PHONE_HREF}">{ICON["phone"]}Обади се</a>
  <a class="btn btn-ghost" href="{DIRECTIONS}" rel="noopener" target="_blank">{ICON["route"]}Упътване</a>
</div>
<script src="/js/site.js?v={CSS_V}" defer></script>'''


def picture(name, alt, sizes, mode="lazy", cls=""):
    sets = MANIFEST[name]
    ws = sorted(int(w) for w in sets)
    w0, h0 = sets[str(ws[0])]
    avif = ", ".join(f"/images/{name}-{w}.avif {w}w" for w in ws)
    webp = ", ".join(f"/images/{name}-{w}.webp {w}w" for w in ws)
    load = 'fetchpriority="high" decoding="async"' if mode == "eager" else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<picture><source type="image/avif" srcset="{avif}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{webp}" sizes="{sizes}">'
            f'<img src="/images/{name}-{ws[0]}.webp" width="{w0}" height="{h0}" alt="{alt}" {load}{c}></picture>')


def preload(name, sizes):
    ws = sorted(int(w) for w in MANIFEST[name])
    avif = ", ".join(f"/images/{name}-{w}.avif {w}w" for w in ws)
    return f'<link rel="preload" as="image" type="image/avif" imagesrcset="{avif}" imagesizes="{sizes}" fetchpriority="high">'


def prefix_root_paths(html: str) -> str:
    """Префиксва root-absolute пътища с /vetkostinbrod за GitHub Pages."""
    if BASE in ("", "/"):
        return html

    def add_base(path: str) -> str:
        if path.startswith(BASE + "/") or path == BASE:
            return path
        return BASE + path

    def fix_attr(m):
        return f'{m.group(1)}="{add_base(m.group(2))}"'

    html = re.sub(r'\b(href|src|action)="(/[^"]*)"', fix_attr, html)

    def fix_srcset_like(attr):
        def _fix(m):
            parts = []
            for chunk in m.group(1).split(","):
                chunk = chunk.strip()
                if not chunk:
                    continue
                url, *rest = chunk.split(" ", 1)
                if url.startswith("/"):
                    url = add_base(url)
                parts.append(url + ((" " + rest[0]) if rest else ""))
            return f'{attr}="' + ", ".join(parts) + '"'

        return _fix

    html = re.sub(r'srcset="([^"]+)"', fix_srcset_like("srcset"), html)
    html = re.sub(r'imagesrcset="([^"]+)"', fix_srcset_like("imagesrcset"), html)
    html = html.replace("url(/images/", f"url({BASE}/images/")
    return html


def render(src):
    html = src.read_text(encoding="utf-8")
    html = re.sub(r"<!--header:([\w.-]+)-->", lambda m: header(m.group(1)), html)
    html = html.replace("<!--footer-->", footer())
    html = html.replace("{{CSS_V}}", CSS_V)
    html = html.replace("{{SITE}}", SITE).replace("{{BASE}}", BASE)
    html = html.replace("https://vetkostinbrod.bg", SITE)
    for k, v in ICON.items():
        html = html.replace("{{i:" + k + "}}", v)
    html = html.replace("{{PHONE}}", PHONE).replace("{{PHONE_HREF}}", PHONE_HREF).replace("{{DIRECTIONS}}", DIRECTIONS)
    html = re.sub(r"<!--preload:([\w-]+)\|([^>]*?)-->", lambda m: preload(m.group(1), m.group(2)), html)
    html = re.sub(
        r"<!--img:([\w-]+)\|([^|]*)\|([^|]*?)(?:\|(\w+))?(?:\|([\w -]+))?-->",
        lambda m: picture(m.group(1), m.group(2), m.group(3), m.group(4) or "lazy", m.group(5) or ""),
        html,
    )
    html = prefix_root_paths(html)
    left = re.findall(r"<!--(?:img|preload|header):[^>]*-->|\{\{[^}]+\}\}", html)
    if left:
        raise SystemExit(f"{src.name}: unresolved {left[:3]}")
    (ROOT / src.name).write_text(html, encoding="utf-8", newline="\n")
    print("built", src.name, len(html.encode()) // 1024, "KB")


for p in sorted(PAGES.glob("*.html")):
    render(p)
