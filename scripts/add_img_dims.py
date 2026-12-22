"""Add explicit width and height attributes to local <img> tags to prevent CLS."""
import re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG_RE = re.compile(r"<img\b[^>]*>", re.I)
SRC_RE = re.compile(r'\bsrc="([^"]+)"')
VB_RE = re.compile(r'viewBox="[\d.\-]+\s+[\d.\-]+\s+([\d.]+)\s+([\d.]+)"')
CACHE = {}


def dims_of(path: Path):
    key = str(path.resolve())
    if key in CACHE:
        return CACHE[key]
    res = None
    if path.is_file():
        if path.suffix.lower() == ".svg":
            m = VB_RE.search(path.read_text(encoding="utf-8", errors="ignore")[:1000])
            if m:
                res = (round(float(m.group(1))), round(float(m.group(2))))
        else:
            try:
                with Image.open(path) as im:
                    res = im.size
            except Exception:
                res = None
    CACHE[key] = res
    return res


def process_html(html_path: Path) -> int:
    s = html_path.read_text(encoding="utf-8")
    added = 0

    def repl(m):
        nonlocal added
        tag = m.group(0)
        if re.search(r"\bwidth=", tag) and re.search(r"\bheight=", tag):
            return tag
        sm = SRC_RE.search(tag)
        if not sm:
            return tag
        src = sm.group(1).split("?")[0].split("#")[0]
        if src.startswith(("http://", "https://", "data:", "//")):
            return tag
        target = (html_path.parent / src).resolve()
        d = dims_of(target)
        if not d:
            return tag
        w, h = d
        attrs = ""
        if not re.search(r"\bwidth=", tag):
            attrs += f' width="{w}"'
        if not re.search(r"\bheight=", tag):
            attrs += f' height="{h}"'
        added += 1
        if tag.endswith("/>"):
            return tag[:-2].rstrip() + attrs + " />"
        return tag[:-1] + attrs + ">"

    out = IMG_RE.sub(repl, s)
    if added:
        html_path.write_text(out, encoding="utf-8", newline="")
    return added


def main():
    total_files = 0
    total_imgs = 0
    for p in ROOT.rglob("*.html"):
        n = process_html(p)
        if n:
            total_files += 1
            total_imgs += n
    print(f"img dims: {total_imgs} images updated across {total_files} HTML files")


if __name__ == "__main__":
    main()
