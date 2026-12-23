"""Static translations of the main pages (home, lessons, rental, packages, surf, kite, contact).

Usage (from the project root):
    python scripts/build_i18n.py               build every ENABLED language + hreflang on English pages
    python scripts/build_i18n.py todo fr       write content/i18n/_todo/fr/*.json = strings still untranslated

Translations live in content/i18n/<lang>/*.json as {"English text": "translation"}; the optional
"__js__" object maps literal snippets inside inline scripts. Run after build_subpages.py, because
the English pages are the source text.
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_blog  # noqa: E402
import add_img_dims  # noqa: E402
import clean_urls  # noqa: E402
from i18n_config import ENABLED, FOLDER, KEYS, MAIN, main_path, main_url  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
I18N = ROOT / "content" / "i18n"
SITE = build_blog.SITE
HREFLANG, OG_LOCALE, HTML_LANG = build_blog.HREFLANG, build_blog.OG_LOCALE, build_blog.HTML_LANG
ALL_LANGS = build_blog.LANG_CODES
FLATPICKR_L10N = {"fr": "fr", "es": "es", "de": "de", "it": "it", "nl": "nl", "ja": "ja", "zh-CN": "zh"}

TOKEN = re.compile(r"""(<!--.*?-->|<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>|<(?:[^>"']|"[^"]*"|'[^']*')+>)""", re.S | re.I)
ATTR = re.compile(r"""(\s)([a-zA-Z_:][-a-zA-Z0-9_:.]*)(\s*=\s*)("[^"]*"|'[^']*')""")
TEXT_ATTRS = {"alt", "title", "placeholder", "aria-label"}
URL_ATTRS = {"href", "src", "poster", "data-src"}
META_NAMES = {"description", "twitter:title", "twitter:description", "twitter:image:alt"}
META_PROPS = {"og:title", "og:description", "og:image:alt"}
JSONLD_TEXT = {"name", "text", "description", "headline", "alternateName", "caption"}
NOTRANS = {"Essaouira Wing Foil School", "The Hunter", "Duotone", "Eleveight", "IWO", "ISA", "VDWS", "IKO",
           "WhatsApp", "Instagram", "Facebook", "YouTube", "TikTok", "Tripadvisor", "Google", "GetYourGuide",
           "Trustpilot", "Airbnb", "Booking.com", "ESSAOUIRA", "WING FOIL SCHOOL", "Essaouira", "Morocco"}


def norm(raw):
    return " ".join(html.unescape(raw).split())


def wants(s):
    return bool(re.search(r"[A-Za-z]", s)) and not re.fullmatch(r"[\w.+-]+@[\w.-]+|https?://\S+", s)


def load(lang):
    tr, js = {}, {}
    for f in sorted((I18N / lang).glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        js.update(data.pop("__js__", {}))
        tr.update(data)
    return tr, js


def tag_name(tag):
    m = re.match(r"<\s*([a-zA-Z0-9]+)", tag)
    return m.group(1).lower() if m else ""


def attrs_of(tag):
    return {m.group(2).lower(): html.unescape(m.group(4)[1:-1]) for m in ATTR.finditer(tag)}


# ---------------------------------------------------------------- extraction
def jsonld_strings(x, key=None):
    if isinstance(x, dict):
        return [s for k, v in x.items() for s in jsonld_strings(v, k)]
    if isinstance(x, list):
        return [s for v in x for s in jsonld_strings(v, key)]
    if isinstance(x, str) and key in JSONLD_TEXT and not x.startswith("http"):
        s = " ".join(x.split())
        return [s] if wants(s) else []
    return []


def strings_of(page_html):
    out = []
    for i, part in enumerate(TOKEN.split(page_html)):
        if i % 2 == 0:
            s = norm(part)
            if s and wants(s):
                out.append(s)
            continue
        name = tag_name(part)
        if name == "script" and "application/ld+json" in part.split(">", 1)[0]:
            out += jsonld_strings(json.loads(re.sub(r"^<script[^>]*>|</script>$", "", part.strip())))
            continue
        if name in ("script", "style") or part.startswith("<!--"):
            continue
        a = attrs_of(part)
        if name == "meta":
            if a.get("name") in META_NAMES or a.get("property") in META_PROPS:
                out.append(norm(a.get("content", "")))
            continue
        out += [norm(a[k]) for k in TEXT_ATTRS if a.get(k) and wants(norm(a[k]))]
    return out


def todo(lang):
    tr, _ = load(lang)
    seen, total = set(), 0
    target = I18N / "_todo" / lang
    target.mkdir(parents=True, exist_ok=True)
    for old in target.glob("*.json"):
        old.unlink()
    for n, page in enumerate(MAIN["en"], 1):
        missing = []
        for s in strings_of((ROOT / page).read_text(encoding="utf-8")):
            if s in seen or s in tr or s in NOTRANS:
                continue
            seen.add(s)
            missing.append(s)
        total += len(missing)
        (target / f"{n:02d}-{page.replace('.html', '')}.json").write_text(
            json.dumps(missing, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{page}: {len(missing)} missing")
    print(f"{lang}: {total} strings to translate -> {target}")


# ---------------------------------------------------------------- page building
class Page:
    def __init__(self, lang, key, tr, js, slug_map, built):
        self.lang, self.key, self.tr, self.js = lang, key, tr, js
        self.slug_map, self.built = slug_map, built
        self.pre = "../" if FOLDER[lang] else ""
        self.missing = set()

    def t(self, raw):
        s = norm(raw)
        if self.lang == "en" or not s or not wants(s) or s in NOTRANS:
            return None
        if s in self.tr:
            return self.tr[s]
        self.missing.add(s)
        return None

    def url(self, value):
        if self.lang == "en":
            return value
        if re.match(r"^(?:[a-z]+:|//|#|/)", value, re.I) or not value:
            return value
        m = re.match(r"^([^#?]*)(.*)$", value)
        path, rest = m.group(1), m.group(2)
        if path in MAIN["en"]:
            return MAIN[self.lang][MAIN["en"].index(path)] + rest
        if path == "blog.html":
            return path + rest
        bm = re.fullmatch(r"blog/([^/]+)\.html", path)
        if bm and bm.group(1) in self.slug_map:
            return f"blog/{self.slug_map[bm.group(1)]}.html" + rest
        return self.pre + value

    def abs_main(self, value):
        for k in KEYS:
            if value.rstrip("/") == main_url(SITE, "en", k).rstrip("/") or value == f"{SITE}/{MAIN['en'][KEYS.index(k)]}":
                return main_url(SITE, self.lang, k)
        return value

    def tag(self, tag):
        name = tag_name(tag)
        if not name or tag.startswith("</") or tag.startswith("<!"):
            return tag
        a = attrs_of(tag)
        if name == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            return ""
        if name == "meta" and (a.get("name") == "page-lang" or a.get("property", "").startswith("og:locale")):
            return ""

        def repl(m):
            k, v = m.group(2).lower(), html.unescape(m.group(4)[1:-1])
            new = None
            if name == "html" and k == "lang":
                new = HTML_LANG[self.lang]
            elif name == "meta" and k == "content":
                if a.get("name") in META_NAMES or a.get("property") in META_PROPS:
                    new = self.t(v)
                elif a.get("property") == "og:url":
                    new = self.abs_main(v)
            elif name == "link" and k == "href" and a.get("rel") == "canonical":
                new = main_url(SITE, self.lang, self.key)
            elif k in TEXT_ATTRS:
                new = self.t(v)
            elif k in URL_ATTRS:
                new = self.url(v)
            elif k == "srcset":
                new = ", ".join(self.url(p.strip()) for p in v.split(","))
            elif k == "style" and "url(" in v:
                new = re.sub(r"url\((['\"]?)([^'\")]+)\1\)", lambda u: f"url({u.group(1)}{self.url(u.group(2))}{u.group(1)})", v)
            if new is None or new == v:
                return m.group(0)
            return f'{m.group(1)}{k}{m.group(3)}"{html.escape(new, quote=True)}"'

        return ATTR.sub(repl, tag)

    def jsonld(self, body):
        data = json.loads(body)

        def walk(x, key=None):
            if isinstance(x, dict):
                return {k: walk(v, k) for k, v in x.items()}
            if isinstance(x, list):
                return [walk(v, key) for v in x]
            if isinstance(x, str):
                if x.startswith("http"):
                    return self.abs_main(x)
                if self.lang == "en":
                    return x
                s = " ".join(x.split())
                if s in self.tr:
                    return self.tr[s]
                if key in JSONLD_TEXT and wants(s) and s not in NOTRANS:
                    self.missing.add(s)
                return x
            return x

        if "\n" in body.strip():
            return json.dumps(walk(data), ensure_ascii=False, indent=2).replace("\n", "\n  ")
        return json.dumps(walk(data), ensure_ascii=False, separators=(",", ":"))

    def script(self, token):
        m = re.match(r"(<script\b[^>]*>)(.*?)(</script>)", token, re.S | re.I)
        open_tag, body, close = m.groups()
        a = attrs_of(open_tag)
        if a.get("id") == "lang-alternates":
            return ""
        open_tag = self.tag(open_tag)
        if a.get("type") == "application/ld+json":
            return f"{open_tag}\n  {self.jsonld(body)}\n  {close}"
        if self.lang != "en":
            for src, dst in self.js.items():
                body = body.replace(src, dst)
            fl = FLATPICKR_L10N.get(self.lang)
            if "const fpDep = flatpickr(" in body:
                body = body.replace("const fpDep = flatpickr(", f"flatpickr.localize(flatpickr.l10ns.{fl});\n    const fpDep = flatpickr(")
            if a.get("src", "").endswith("cdn.jsdelivr.net/npm/flatpickr"):
                close += f'\n  <script src="https://cdn.jsdelivr.net/npm/flatpickr/dist/l10n/{fl}.js" defer></script>'
        return open_tag + body + close

    def head_block(self):
        langs = ["en"] + self.built
        alts = [f'  <link rel="alternate" hreflang="{HREFLANG[c]}" href="{main_url(SITE, c, self.key)}" />' for c in langs]
        alts.append(f'  <link rel="alternate" hreflang="x-default" href="{main_url(SITE, "en", self.key)}" />')
        locales = [f'  <meta property="og:locale" content="{OG_LOCALE[self.lang]}" />']
        locales += [f'  <meta property="og:locale:alternate" content="{OG_LOCALE[c]}" />' for c in langs if c != self.lang]
        switch = {c: self.pre + main_path(c, self.key) for c in langs}
        return "\n".join([f'  <meta name="page-lang" content="{self.lang}" />', *alts, *locales,
                          f'  <script type="application/json" id="lang-alternates">{json.dumps(switch, ensure_ascii=False)}</script>'])

    def render(self, source):
        out = []
        for i, part in enumerate(TOKEN.split(source)):
            if i % 2 == 0:
                new = self.t(part)
                if new is None:
                    out.append(part)
                else:
                    lead = part[: len(part) - len(part.lstrip())]
                    trail = part[len(part.rstrip()):]
                    out.append(lead + html.escape(new, quote=False) + trail)
            elif part.startswith("<!--"):
                out.append("" if "HREFLANG" in part else part)
            elif tag_name(part) == "script":
                out.append(self.script(part))
            elif tag_name(part) == "style":
                out.append(part if self.lang == "en" else re.sub(r"url\((['\"]?)(?!data:|https?:|/)([^'\")]+)\1\)", lambda u: f"url({u.group(1)}{self.pre}{u.group(2)}{u.group(1)})", part))
            else:
                new = self.tag(part)
                if tag_name(part) == "link" and attrs_of(part).get("rel") == "canonical":
                    new += "\n" + self.head_block()
                out.append(new)
        page = "".join(out)
        return re.sub(r"\n[ \t]*\n(?:[ \t]*\n)+", "\n\n", page)


def main():
    built = [l for l in ENABLED if (I18N / l).is_dir()]
    arts = build_blog.load_articles()
    for lang in ["en"] + built:
        tr, js = load(lang) if lang != "en" else ({}, {})
        slug_map = {a["langs"]["en"]["slug"]: a["langs"][lang]["slug"] for a in arts}
        missing = set()
        for key in KEYS:
            src = (ROOT / MAIN["en"][KEYS.index(key)]).read_text(encoding="utf-8")
            page = Page(lang, key, tr, js, slug_map, built)
            out = page.render(src)
            dest = ROOT / main_path(lang, key)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(out, encoding="utf-8")
            missing |= page.missing
        note = ""
        if missing:
            report = I18N / "_todo" / f"{lang}-missing.json"
            report.parent.mkdir(parents=True, exist_ok=True)
            report.write_text(json.dumps(sorted(missing), ensure_ascii=False, indent=1), encoding="utf-8")
            note = f" ({len(missing)} strings still in English -> {report.name})"
        print(f"{lang}: {len(KEYS)} main pages{note}")
    (ROOT / "sitemap.xml").write_text(build_blog.build_sitemap(arts), encoding="utf-8")
    print("sitemap.xml refreshed")
    add_img_dims.main()
    clean_urls.main()
    build_css()


def build_css():
    cmd = "npx --yes tailwindcss@3 -i assets/css/tailwind.src.css -o assets/css/tailwind.css --minify"
    try:
        subprocess.run(cmd, cwd=ROOT, shell=True, check=True, capture_output=True)
        print("assets/css/tailwind.css compiled")
    except (OSError, subprocess.CalledProcessError) as err:
        print(f"WARNING: Tailwind CSS not compiled ({err}); run: {cmd}")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "todo":
        todo(sys.argv[2])
    else:
        main()
