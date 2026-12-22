"""Localised URLs of the main (non-blog) pages, shared by build_i18n.py and build_blog.py.

A language goes into ENABLED only once content/i18n/<lang>/ translates every string of the
English main pages; until then its visitors fall back to the English page + Google Translate.
"""

ENABLED = ["fr"]

FOLDER = {"en": "", "fr": "fr", "es": "es", "de": "de", "it": "it", "nl": "nl", "ja": "ja", "zh-CN": "zh"}

KEYS = ["home", "lessons", "rental", "packages", "surf", "kite", "contact"]

MAIN = {
    "en": ["index.html", "wing-foil-lessons.html", "wing-foil-rental.html", "wing-foil-packages.html",
           "surf-essaouira.html", "kitesurf-essaouira.html", "contact.html"],
    "fr": ["index.html", "cours-wingfoil-essaouira.html", "location-wingfoil-essaouira.html",
           "packages-wingfoil-essaouira.html", "surf-essaouira.html", "kitesurf-essaouira.html", "contact.html"],
    "es": ["index.html", "clases-wingfoil-essaouira.html", "alquiler-wingfoil-essaouira.html",
           "paquetes-wingfoil-essaouira.html", "surf-essaouira.html", "kitesurf-essaouira.html", "contacto.html"],
    "de": ["index.html", "wingfoil-kurse-essaouira.html", "wingfoil-verleih-essaouira.html",
           "wingfoil-pakete-essaouira.html", "surfen-essaouira.html", "kitesurfen-essaouira.html", "kontakt.html"],
    "it": ["index.html", "lezioni-wingfoil-essaouira.html", "noleggio-wingfoil-essaouira.html",
           "pacchetti-wingfoil-essaouira.html", "surf-essaouira.html", "kitesurf-essaouira.html", "contatti.html"],
    "nl": ["index.html", "wingfoil-lessen-essaouira.html", "wingfoil-verhuur-essaouira.html",
           "wingfoil-pakketten-essaouira.html", "surfen-essaouira.html", "kitesurfen-essaouira.html", "contact.html"],
    "ja": ["index.html", "wing-foil-lessons.html", "wing-foil-rental.html", "wing-foil-packages.html",
           "surf-essaouira.html", "kitesurf-essaouira.html", "contact.html"],
    "zh-CN": ["index.html", "wing-foil-lessons.html", "wing-foil-rental.html", "wing-foil-packages.html",
              "surf-essaouira.html", "kitesurf-essaouira.html", "contact.html"],
}


def main_path(lang, key):
    """Site-root-relative path of a main page, falling back to English if lang isn't published."""
    if lang != "en" and lang not in ENABLED:
        lang = "en"
    folder = FOLDER[lang]
    name = MAIN[lang][KEYS.index(key)]
    return f"{folder}/{name}" if folder else name


def main_url(site, lang, key):
    """Absolute public URL (folder root for home pages)."""
    path = main_path(lang, key)
    if key == "home":
        path = path[: -len("index.html")]
    return f"{site}/{path}"
