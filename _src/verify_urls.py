from pathlib import Path

root = Path(__file__).resolve().parent.parent
# llms
llms = root / "llms.txt"
llms.write_text(
    llms.read_text(encoding="utf-8").replace(
        "https://vetkostinbrod.bg", "https://vuichovanio1.github.io/vetkostinbrod"
    ),
    encoding="utf-8",
)

h = (root / "index.html").read_text(encoding="utf-8")
bad = [l for l in h.splitlines() if "vetkostinbrod/vetkostinbrod" in l or "vetkostinbrod.bg" in l]
print("bad lines", len(bad))
for line in bad[:5]:
    print(" ", line[:140])
checks = [
    'canonical',
    'og:image',
    'stylesheet',
    'imagesrcset',
    'srcset=',
    'href="/vetkostinbrod/"',
    'href="/"',
]
for s in checks:
    i = h.find(s)
    print(s, "->", repr(h[i : i + 130].split("\n")[0]) if i >= 0 else "MISSING")
