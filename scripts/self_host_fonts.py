"""Download Barlow / Barlow Condensed (latin) from Google Fonts, self-host them and
generate @font-face rules plus metric-matched fallbacks to avoid layout shift on swap."""
import io
import re
import urllib.request
from pathlib import Path

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
CSS_OUT = ROOT / "assets" / "css" / "fonts.css"
GOOGLE = ("https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700;800"
          "&family=Barlow+Condensed:wght@600;700;800&display=swap")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/130.0 Safari/537.36")

SAMPLE = "Fly Above the Water in Essaouira wing foil lessons rental packages 0123456789"
# Average sample width (per em) of the local fallback fonts, measured from Windows Arial.
ARIAL_AVG = {"400": 0.462, "700": 0.4915}
FALLBACK_SRC = {"400": "local('Arial'),local('ArialMT')", "700": "local('Arial Bold'),local('Arial-BoldMT')"}


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def avg_width(font):
    cmap = font.getBestCmap()
    hmtx = font["hmtx"]
    widths = [hmtx[cmap[ord(c)]][0] for c in SAMPLE if ord(c) in cmap]
    return sum(widths) / len(widths)


def main():
    FONTS.mkdir(parents=True, exist_ok=True)
    css = fetch(GOOGLE).decode("utf-8")
    blocks = re.findall(r"/\* ([\w-]+) \*/\s*@font-face\s*\{(.*?)\}", css, re.S)
    faces, metrics = [], {}
    for subset, body in blocks:
        if subset != "latin":
            continue
        family = re.search(r"font-family:\s*'([^']+)'", body).group(1)
        weight = re.search(r"font-weight:\s*(\d+)", body).group(1)
        url = re.search(r"url\((https://[^)]+\.woff2)\)", body).group(1)
        urange = re.search(r"unicode-range:\s*([^;]+);", body).group(1).strip()
        slug = family.lower().replace(" ", "-")
        name = f"{slug}-{weight}.woff2"
        data = fetch(url)
        (FONTS / name).write_bytes(data)
        faces.append((family, weight, name, urange))
        if weight in ("400", "700"):
            f = TTFont(io.BytesIO(data))
            upm = f["head"].unitsPerEm
            hhea = f["hhea"]
            metrics[(family, weight)] = {
                "asc": hhea.ascent / upm,
                "desc": abs(hhea.descent) / upm,
                "gap": hhea.lineGap / upm,
                "avg": avg_width(f) / upm,
            }
        print(f"saved {name} ({len(data)//1024} KB)")

    out = []
    for family, weight, name, urange in faces:
        out.append(
            f"@font-face{{font-family:'{family}';font-style:normal;font-weight:{weight};"
            f"font-display:swap;src:url(../fonts/{name}) format('woff2');unicode-range:{urange}}}"
        )
    for (family, weight), m in metrics.items():
        size = m["avg"] / ARIAL_AVG[weight]
        out.append(
            f"@font-face{{font-family:'{family} Fallback';font-weight:{weight};src:{FALLBACK_SRC[weight]};"
            f"size-adjust:{size*100:.2f}%;ascent-override:{m['asc']/size*100:.2f}%;"
            f"descent-override:{m['desc']/size*100:.2f}%;line-gap-override:{m['gap']/size*100:.2f}%}}"
        )
    CSS_OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {CSS_OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
