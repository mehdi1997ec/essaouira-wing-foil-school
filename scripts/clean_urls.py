"""Strip .html from internal links, canonicals, JSON-LD, lang-alternates, sitemap.xml and llms.txt."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.essaouirawingfoilschool.com"

# Replace .../index.html -> .../ and .../page.html -> .../page (keeping #hash or ?query)
ABS_RE = re.compile(r"(https://www\.essaouirawingfoilschool\.com/[^\s\"'<>?#]*?)\.html(?=[\"'<>?#\s])")
HREF_RE = re.compile(r'(\bhref=")([^":<>?#]+?)\.html((?:[?#][^"]*)?")')
ALT_RE = re.compile(r'(<script type="application/json" id="lang-alternates">)(.*?)(</script>)', re.S)


def clean_abs(m):
    u = m.group(1)
    if u.endswith("/index"):
        return u[:-5]
    return u


def clean_href(m):
    pre, path, suf = m.group(1), m.group(2), m.group(3)
    if path == "index":
        return f'{pre}./{suf}'
    if path.endswith("/index"):
        return f'{pre}{path[:-5]}{suf}'
    return f'{pre}{path}{suf}'


def clean_alt(m):
    head, body, tail = m.group(1), m.group(2), m.group(3)
    body = re.sub(r'((?:"(?:[^"\\]*)/)?index)\.html"', lambda x: (x.group(1)[:-5] or "./") + '"', body)
    body = re.sub(r'("[^"\\]+?)\.html"', r'\1"', body)
    return head + body + tail


def clean_text(s: str) -> str:
    s = ABS_RE.sub(clean_abs, s)
    s = HREF_RE.sub(clean_href, s)
    s = ALT_RE.sub(clean_alt, s)
    return s


def main():
    n = 0
    for p in ROOT.rglob("*.html"):
        if "node_modules" in p.parts:
            continue
        s = p.read_text(encoding="utf-8")
        out = clean_text(s)
        if out != s:
            p.write_text(out, encoding="utf-8", newline="")
            n += 1
    for extra in ("sitemap.xml", "llms.txt"):
        p = ROOT / extra
        if p.exists():
            s = p.read_text(encoding="utf-8")
            out = ABS_RE.sub(clean_abs, s)
            if out != s:
                p.write_text(out, encoding="utf-8", newline="")
    print(f"clean URLs: {n} HTML files + sitemap.xml + llms.txt updated")


if __name__ == "__main__":
    main()
