"""Multilingual static blog generator.

Source articles live in content/blog/*.txt — one file per article, one block per language:

    id: my-article
    date: 2026-12-01
    image: assets/xxx.jpg

    === en ===
    slug: my-article
    title: ...
    description: ...
    category: ...
    image_alt: ...
    ---
    Markdown-like body (## h2, ### h3, - list, 1. list, > callout, | table |, **bold**, [text](@lessons)).

Run:  python scripts/build_blog.py
"""
import html
import json
import math
import re
from datetime import date
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from i18n_config import main_path, main_url  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "blog"
SITE = "https://www.essaouirawingfoilschool.com"
WA = "212601182921"
TODAY = date.today().isoformat()

# code, folder, hreflang, og locale, html lang
LANGS = [
    ("en", "", "en", "en_US", "en"),
    ("fr", "fr", "fr", "fr_FR", "fr"),
    ("es", "es", "es", "es_ES", "es"),
    ("de", "de", "de", "de_DE", "de"),
    ("it", "it", "it", "it_IT", "it"),
    ("nl", "nl", "nl", "nl_NL", "nl"),
    ("ja", "ja", "ja", "ja_JP", "ja"),
    ("zh-CN", "zh", "zh-Hans", "zh_CN", "zh-Hans"),
]
LANG_CODES = [l[0] for l in LANGS]
FOLDER = {l[0]: l[1] for l in LANGS}
HREFLANG = {l[0]: l[2] for l in LANGS}
OG_LOCALE = {l[0]: l[3] for l in LANGS}
HTML_LANG = {l[0]: l[4] for l in LANGS}

PAGES = {
    "home": "index.html", "lessons": "wing-foil-lessons.html", "rental": "wing-foil-rental.html",
    "packages": "wing-foil-packages.html", "surf": "surf-essaouira.html",
    "kite": "kitesurf-essaouira.html", "contact": "contact.html",
}

UI = {
    "en": dict(
        nav=["Home", "Wing Foil Lessons", "Wing Foil Rental", "Wing Foil Packages", "Surf", "Kitesurf", "Blog", "Contact Us"],
        book_now="Book Now", kicker="Local Journal & Guides",
        h1="Wing Foil, Kitesurf & Surf Blog — Essaouira",
        intro="Practical wind guides, gear advice and local spot knowledge written by our certified Essaouira coaches.",
        index_title="Essaouira Watersports Blog | Wing Foil, Kitesurf & Surf Guides",
        index_desc="Local guides for wing foil, kitesurf and surf in Essaouira, Morocco: best wind season, spots, gear sizes, Essaouira vs Dakhla and booking tips.",
        read="Read article", min_read="{n} min read", related="You may also like", toc="In this article",
        cta_kicker="Ready to ride?",
        cta_title="Send us your dates and your level — we'll match you with the right session.",
        cta_text="Lessons, rental or a full package on Essaouira Main Beach. We reply quickly on WhatsApp with availability and the best wind windows for your stay.",
        cta_book="Book a Lesson", cta_wa="Chat on WhatsApp", back="← All articles",
        footer="© 2027 Essaouira Wing Foil School · Main Beach, Essaouira, Morocco",
        created="Website Created by", ask="Ask our coaches →",
        by="By the Essaouira Wing Foil School coaches",
        side_title="Learn with certified coaches",
        side_text="Group, semi-private and private 2-hour lessons with radio helmets, 2027 Duotone & Eleveight gear and beach quad support.",
        side_btn="See lessons & prices", skip="Skip to content",
        months=["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
        date_fmt="{d} {m} {y}",
    ),
    "fr": dict(
        nav=["Accueil", "Cours de wingfoil", "Location wingfoil", "Séjours wingfoil", "Surf", "Kitesurf", "Blog", "Contact"],
        book_now="Réserver", kicker="Journal local & guides",
        h1="Blog wingfoil, kitesurf et surf à Essaouira",
        intro="Guides du vent, conseils matériel et connaissance des spots, rédigés par nos moniteurs certifiés d'Essaouira.",
        index_title="Blog sports nautiques Essaouira | Guides wingfoil, kitesurf et surf",
        index_desc="Guides locaux du wingfoil, du kitesurf et du surf à Essaouira (Maroc) : meilleure saison de vent, spots, tailles de matériel, Essaouira ou Dakhla et conseils de réservation.",
        read="Lire l'article", min_read="{n} min de lecture", related="À lire aussi", toc="Dans cet article",
        cta_kicker="Prêt à rider ?",
        cta_title="Envoyez-nous vos dates et votre niveau, nous vous proposerons la séance idéale.",
        cta_text="Cours, location ou séjour complet sur la plage principale d'Essaouira. Nous répondons rapidement sur WhatsApp avec nos disponibilités et les meilleurs créneaux de vent pour votre séjour.",
        cta_book="Réserver un cours", cta_wa="Discuter sur WhatsApp", back="← Tous les articles",
        footer="© 2027 Essaouira Wing Foil School · Plage principale, Essaouira, Maroc",
        created="Créé par", ask="Posez vos questions à nos moniteurs →",
        by="Par les moniteurs d'Essaouira Wing Foil School",
        side_title="Apprenez avec des moniteurs certifiés",
        side_text="Cours de 2 heures en groupe, semi-privés ou privés, avec casques radio, matériel Duotone et Eleveight 2027 et assistance en quad sur la plage.",
        side_btn="Voir les cours et les tarifs", skip="Aller au contenu",
        months=["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"],
        date_fmt="{d} {m} {y}",
    ),
    "es": dict(
        nav=["Inicio", "Clases de wing foil", "Alquiler de wing foil", "Paquetes de wing foil", "Surf", "Kitesurf", "Blog", "Contacto"],
        book_now="Reservar", kicker="Diario local y guías",
        h1="Blog de wing foil, kitesurf y surf en Essaouira",
        intro="Guías de viento, consejos de material y conocimiento de los spots locales, escritos por nuestros instructores certificados de Essaouira.",
        index_title="Blog de deportes acuáticos en Essaouira | Guías de wing foil, kitesurf y surf",
        index_desc="Guías locales de wing foil, kitesurf y surf en Essaouira (Marruecos): mejor temporada de viento, spots, tallas de material, Essaouira o Dakhla y consejos para reservar.",
        read="Leer artículo", min_read="{n} min de lectura", related="También te puede interesar", toc="En este artículo",
        cta_kicker="¿Listo para navegar?",
        cta_title="Envíanos tus fechas y tu nivel y te propondremos la sesión adecuada.",
        cta_text="Clases, alquiler o un paquete completo en la playa principal de Essaouira. Respondemos rápido por WhatsApp con la disponibilidad y las mejores ventanas de viento para tu estancia.",
        cta_book="Reservar una clase", cta_wa="Escríbenos por WhatsApp", back="← Todos los artículos",
        footer="© 2027 Essaouira Wing Foil School · Playa principal, Essaouira, Marruecos",
        created="Creado por", ask="Pregunta a nuestros instructores →",
        by="Por los instructores de Essaouira Wing Foil School",
        side_title="Aprende con instructores certificados",
        side_text="Clases de 2 horas en grupo, semiprivadas o privadas, con cascos con radio, material Duotone y Eleveight 2027 y asistencia en quad desde la playa.",
        side_btn="Ver clases y precios", skip="Ir al contenido",
        months=["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
        date_fmt="{d} de {m} de {y}",
    ),
    "de": dict(
        nav=["Startseite", "Wingfoil-Kurse", "Wingfoil-Verleih", "Wingfoil-Pakete", "Surfen", "Kitesurfen", "Blog", "Kontakt"],
        book_now="Jetzt buchen", kicker="Lokales Journal & Ratgeber",
        h1="Wingfoil-, Kitesurf- und Surf-Blog aus Essaouira",
        intro="Praktische Windratgeber, Materialtipps und lokales Spotwissen – geschrieben von unseren zertifizierten Lehrern in Essaouira.",
        index_title="Wassersport-Blog Essaouira | Ratgeber für Wingfoil, Kitesurfen und Surfen",
        index_desc="Lokale Ratgeber für Wingfoil, Kitesurfen und Surfen in Essaouira, Marokko: beste Windsaison, Spots, Materialgrößen, Essaouira oder Dakhla und Buchungstipps.",
        read="Artikel lesen", min_read="{n} Min. Lesezeit", related="Das könnte dich auch interessieren", toc="In diesem Artikel",
        cta_kicker="Bereit zum Fahren?",
        cta_title="Schick uns deine Reisedaten und dein Level – wir finden die passende Session für dich.",
        cta_text="Kurse, Verleih oder ein komplettes Paket am Hauptstrand von Essaouira. Wir antworten schnell per WhatsApp mit freien Terminen und den besten Windfenstern für deinen Aufenthalt.",
        cta_book="Kurs buchen", cta_wa="Per WhatsApp schreiben", back="← Alle Artikel",
        footer="© 2027 Essaouira Wing Foil School · Hauptstrand, Essaouira, Marokko",
        created="Erstellt von", ask="Frag unsere Lehrer →",
        by="Von den Lehrern der Essaouira Wing Foil School",
        side_title="Lerne mit zertifizierten Lehrern",
        side_text="2-stündige Gruppen-, Semi-Privat- und Privatkurse mit Funkhelmen, Duotone- und Eleveight-Material 2027 und Quad-Begleitung am Strand.",
        side_btn="Kurse und Preise ansehen", skip="Zum Inhalt springen",
        months=["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"],
        date_fmt="{d}. {m} {y}",
    ),
    "it": dict(
        nav=["Home", "Lezioni di wing foil", "Noleggio wing foil", "Pacchetti wing foil", "Surf", "Kitesurf", "Blog", "Contatti"],
        book_now="Prenota ora", kicker="Diario locale e guide",
        h1="Blog di wing foil, kitesurf e surf a Essaouira",
        intro="Guide pratiche sul vento, consigli sull'attrezzatura e conoscenza degli spot locali, scritti dai nostri istruttori certificati di Essaouira.",
        index_title="Blog sport acquatici Essaouira | Guide di wing foil, kitesurf e surf",
        index_desc="Guide locali di wing foil, kitesurf e surf a Essaouira, in Marocco: migliore stagione del vento, spot, misure dell'attrezzatura, Essaouira o Dakhla e consigli per prenotare.",
        read="Leggi l'articolo", min_read="{n} min di lettura", related="Potrebbe interessarti anche", toc="In questo articolo",
        cta_kicker="Pronto a navigare?",
        cta_title="Inviaci le tue date e il tuo livello: ti proporremo la sessione giusta.",
        cta_text="Lezioni, noleggio o un pacchetto completo sulla spiaggia principale di Essaouira. Rispondiamo rapidamente su WhatsApp con le disponibilità e le migliori finestre di vento per il tuo soggiorno.",
        cta_book="Prenota una lezione", cta_wa="Scrivici su WhatsApp", back="← Tutti gli articoli",
        footer="© 2027 Essaouira Wing Foil School · Spiaggia principale, Essaouira, Marocco",
        created="Creato da", ask="Chiedi ai nostri istruttori →",
        by="A cura degli istruttori di Essaouira Wing Foil School",
        side_title="Impara con istruttori certificati",
        side_text="Lezioni di 2 ore di gruppo, semi-private o private, con caschi radio, attrezzatura Duotone ed Eleveight 2027 e assistenza in quad dalla spiaggia.",
        side_btn="Vedi lezioni e prezzi", skip="Vai al contenuto",
        months=["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"],
        date_fmt="{d} {m} {y}",
    ),
    "nl": dict(
        nav=["Home", "Wingfoillessen", "Wingfoilverhuur", "Wingfoilpakketten", "Surfen", "Kitesurfen", "Blog", "Contact"],
        book_now="Nu boeken", kicker="Lokaal journaal & gidsen",
        h1="Wingfoil-, kitesurf- en surfblog uit Essaouira",
        intro="Praktische windgidsen, materiaaladvies en lokale spotkennis, geschreven door onze gecertificeerde instructeurs in Essaouira.",
        index_title="Watersportblog Essaouira | Gidsen voor wingfoilen, kitesurfen en surfen",
        index_desc="Lokale gidsen voor wingfoilen, kitesurfen en surfen in Essaouira, Marokko: beste windseizoen, spots, materiaalmaten, Essaouira of Dakhla en boekingstips.",
        read="Lees het artikel", min_read="{n} min leestijd", related="Misschien ook interessant", toc="In dit artikel",
        cta_kicker="Klaar om te varen?",
        cta_title="Stuur ons je data en je niveau, dan zoeken we de juiste sessie voor je uit.",
        cta_text="Lessen, verhuur of een compleet pakket op het hoofdstrand van Essaouira. We antwoorden snel via WhatsApp met de beschikbaarheid en de beste windmomenten voor je verblijf.",
        cta_book="Boek een les", cta_wa="Chat via WhatsApp", back="← Alle artikelen",
        footer="© 2027 Essaouira Wing Foil School · Hoofdstrand, Essaouira, Marokko",
        created="Gemaakt door", ask="Vraag het onze instructeurs →",
        by="Door de instructeurs van Essaouira Wing Foil School",
        side_title="Leer met gecertificeerde instructeurs",
        side_text="Groeps-, semi-privé- en privélessen van 2 uur met radiohelmen, Duotone- en Eleveight-materiaal van 2027 en quadbegeleiding op het strand.",
        side_btn="Bekijk lessen en prijzen", skip="Naar de inhoud",
        months=["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"],
        date_fmt="{d} {m} {y}",
    ),
    "ja": dict(
        nav=["ホーム", "ウイングフォイルレッスン", "ウイングフォイルレンタル", "ウイングフォイルパッケージ", "サーフィン", "カイトサーフィン", "ブログ", "お問い合わせ"],
        book_now="今すぐ予約", kicker="現地ジャーナル＆ガイド",
        h1="エッサウィラのウイングフォイル・カイトサーフィン・サーフィンブログ",
        intro="エッサウィラの公認インストラクターが執筆する、風のガイド、ギアのアドバイス、ローカルスポット情報。",
        index_title="エッサウィラ マリンスポーツブログ｜ウイングフォイル・カイトサーフィン・サーフィンガイド",
        index_desc="モロッコ・エッサウィラのウイングフォイル、カイトサーフィン、サーフィンの現地ガイド。ベストシーズン、スポット、ギアサイズ、エッサウィラとダクラの比較、予約のコツを紹介します。",
        read="記事を読む", min_read="約{n}分で読めます", related="こちらもおすすめ", toc="目次",
        cta_kicker="さあ、海へ",
        cta_title="ご希望の日程とレベルをお知らせください。最適なセッションをご提案します。",
        cta_text="エッサウィラのメインビーチで、レッスン、レンタル、パッケージをご用意しています。空き状況と滞在中のベストな風のタイミングを、WhatsAppですぐにご案内します。",
        cta_book="レッスンを予約", cta_wa="WhatsAppで相談", back="← 記事一覧",
        footer="© 2027 Essaouira Wing Foil School · モロッコ・エッサウィラ メインビーチ",
        created="制作：", ask="インストラクターに質問する →",
        by="Essaouira Wing Foil School インストラクター執筆",
        side_title="公認インストラクターから学ぶ",
        side_text="無線ヘルメット、2027年モデルのDuotone・Eleveightギア、ビーチでのバギーサポート付き。グループ、セミプライベート、プライベートの2時間レッスン。",
        side_btn="レッスンと料金を見る", skip="本文へスキップ",
        months=[str(i) for i in range(1, 13)],
        date_fmt="{y}年{m}月{d}日",
    ),
    "zh-CN": dict(
        nav=["首页", "Wing Foil 课程", "Wing Foil 装备租赁", "Wing Foil 套餐", "冲浪", "风筝冲浪", "博客", "联系我们"],
        book_now="立即预订", kicker="本地日志与指南",
        h1="索维拉 Wing Foil、风筝冲浪与冲浪博客",
        intro="由索维拉持证教练撰写的实用风况指南、装备建议和本地浪点知识。",
        index_title="索维拉水上运动博客｜Wing Foil、风筝冲浪与冲浪指南",
        index_desc="摩洛哥索维拉（Essaouira）Wing Foil、风筝冲浪和冲浪本地指南：最佳风季、浪点、装备尺寸、索维拉与达赫拉对比以及预订建议。",
        read="阅读全文", min_read="约 {n} 分钟阅读", related="推荐阅读", toc="本文目录",
        cta_kicker="准备好下水了吗？",
        cta_title="告诉我们您的日期和水平，我们会为您安排最合适的课程。",
        cta_text="我们在索维拉主海滩提供课程、装备租赁和全包套餐，并会通过 WhatsApp 快速回复空位情况以及您停留期间的最佳风况时段。",
        cta_book="预订课程", cta_wa="WhatsApp 咨询", back="← 全部文章",
        footer="© 2027 Essaouira Wing Foil School · 摩洛哥索维拉主海滩",
        created="制作：", ask="咨询我们的教练 →",
        by="Essaouira Wing Foil School 教练团队撰写",
        side_title="跟随持证教练学习",
        side_text="2 小时小组课、半私教课和私教课，配备无线电头盔、2027 款 Duotone 与 Eleveight 装备以及海滩四轮摩托保障。",
        side_btn="查看课程与价格", skip="跳到正文",
        months=[str(i) for i in range(1, 13)],
        date_fmt="{y}年{m}月{d}日",
    ),
}


# ---------------------------------------------------------------- parsing
def parse_article(path):
    raw = path.read_text(encoding="utf-8")
    head, *blocks = re.split(r"^===\s*([a-zA-Z-]+)\s*===\s*$", raw, flags=re.M)
    meta = dict(re.findall(r"^(\w+):\s*(.+?)\s*$", head, flags=re.M))
    langs = {}
    for code, block in zip(blocks[0::2], blocks[1::2]):
        fm, body = block.split("\n---\n", 1)
        data = dict(re.findall(r"^(\w+):\s*(.+?)\s*$", fm, flags=re.M))
        data["body"] = body.strip()
        langs[code] = data
    missing = [c for c in LANG_CODES if c not in langs]
    if missing:
        raise SystemExit(f"{path.name}: missing languages {missing}")
    meta["langs"] = langs
    return meta


def load_articles():
    arts = [parse_article(p) for p in sorted(CONTENT.glob("*.txt"))]
    arts.sort(key=lambda a: a["date"], reverse=True)
    return arts


# ---------------------------------------------------------------- urls
def rel_path(lang, kind, slug=None):
    """Path relative to site root."""
    folder = FOLDER[lang]
    base = f"{folder}/" if folder else ""
    if kind == "index":
        return f"{base}blog.html"
    return f"{base}blog/{slug}.html"


def depth_prefix(path):
    return "../" * path.count("/")


def abs_url(path):
    return f"{SITE}/{path}"


# ---------------------------------------------------------------- markdown
def inline(text, ctx):
    t = html.escape(text, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)

    def link(m):
        label, target = m.group(1), m.group(2)
        ext = target.startswith("http")
        if target.startswith("@post:"):
            other = ctx["by_id"][target[6:]]
            href = ctx["prefix"] + rel_path(ctx["lang"], "post", other["langs"][ctx["lang"]]["slug"])
        elif target.startswith("@"):
            name, _, anchor = target[1:].partition("#")
            href = ctx["prefix"] + main_path(ctx["lang"], name) + (f"#{anchor}" if anchor else "")
        elif target.startswith("wa:"):
            href, ext = f"https://wa.me/{WA}", True
        else:
            href = target
        attrs = ' target="_blank" rel="noopener"' if ext else ""
        return f'<a href="{href}"{attrs}>{label}</a>'

    return re.sub(r"\[(.+?)\]\((.+?)\)", link, t)


def render_body(md, ctx):
    out, toc = [], []
    lines = md.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1
            continue
        if line.startswith("## "):
            n = len(toc) + 1
            text = line[3:].strip()
            toc.append((f"s{n}", text))
            out.append(f'<h2 id="s{n}">{inline(text, ctx)}</h2>')
            i += 1
        elif line.startswith("### "):
            out.append(f"<h3>{inline(line[4:].strip(), ctx)}</h3>")
            i += 1
        elif line.startswith("- ") or re.match(r"^\d+\. ", line):
            ordered = not line.startswith("- ")
            items = []
            while i < len(lines) and (lines[i].startswith("- ") or re.match(r"^\d+\. ", lines[i])):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i]).strip())
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x, ctx)}</li>" for x in items) + f"</{tag}>")
        elif line.startswith("> "):
            buf = []
            while i < len(lines) and lines[i].startswith("> "):
                buf.append(lines[i][2:].strip())
                i += 1
            out.append(f'<aside class="callout"><p>{inline(" ".join(buf), ctx)}</p></aside>')
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head = "".join(f'<th scope="col">{inline(c, ctx)}</th>' for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{inline(c, ctx)}</td>" for c in r) + "</tr>" for r in rows[1:])
            out.append(f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        else:
            buf = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#{2,3} |- |\d+\. |> |\|)", lines[i]):
                buf.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(buf), ctx)}</p>")
    return "\n".join(out), toc


def reading_minutes(md, lang):
    if lang in ("ja", "zh-CN"):
        n = len(re.sub(r"\s", "", md)) / 400
    else:
        n = len(md.split()) / 200
    return max(2, math.ceil(n))


def fmt_date(iso, lang):
    y, m, d = (int(x) for x in iso.split("-"))
    u = UI[lang]
    return u["date_fmt"].format(d=d, m=u["months"][m - 1], y=y)


# ---------------------------------------------------------------- layout
STYLE = """
.glass{background:rgba(255,255,255,.08);backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.18)}
.font-display{font-weight:700 !important;letter-spacing:-0.01em;line-height:1.05}
.prose-blog{font-size:1.075rem;line-height:1.8;color:rgba(3,26,43,.82)}
.prose-blog>*+*{margin-top:1.15rem}
.prose-blog h2{font-family:"Barlow Condensed",Barlow,sans-serif;font-weight:700;font-size:2rem;line-height:1.1;color:#031A2B;margin-top:2.75rem;scroll-margin-top:7rem}
.prose-blog h3{font-weight:700;font-size:1.25rem;color:#031A2B;margin-top:2rem}
.prose-blog a{color:#0B7291;font-weight:600;text-decoration:underline;text-decoration-color:rgba(255,101,61,.5);text-underline-offset:3px}
.prose-blog a:hover{color:#FF653D}
.prose-blog strong{color:#031A2B}
.prose-blog ul,.prose-blog ol{padding-left:0;list-style:none}
.prose-blog li{position:relative;padding-left:1.75rem;margin-top:.6rem}
.prose-blog ul li:before{content:"";position:absolute;left:.35rem;top:.72em;width:.5rem;height:.5rem;border-radius:9999px;background:#FF653D}
.prose-blog ol{counter-reset:n}
.prose-blog ol li{counter-increment:n}
.prose-blog ol li:before{content:counter(n);position:absolute;left:0;top:.2em;width:1.3rem;height:1.3rem;border-radius:9999px;background:#FF653D;color:#fff;font-size:.75rem;font-weight:800;display:flex;align-items:center;justify-content:center}
.prose-blog .callout{border-left:4px solid #FF653D;background:#E8F4F7;border-radius:.75rem;padding:1.1rem 1.4rem;color:#031A2B}
.prose-blog .table-wrap{overflow-x:auto;border-radius:.75rem;box-shadow:0 10px 30px rgba(3,26,43,.08)}
.prose-blog table{width:100%;border-collapse:collapse;font-size:.95rem;background:#fff}
.prose-blog th{background:#031A2B;color:#fff;text-align:left;padding:.8rem 1rem;font-weight:700;border-bottom:3px solid #FF653D}
.prose-blog td{padding:.7rem 1rem;border-top:1px solid rgba(3,26,43,.08)}
.prose-blog tbody tr:nth-child(even){background:#F7FBFC}
"""


def head(lang, title, desc, path, alternates, image, image_alt, og_type, jsonld):
    pre = depth_prefix(path)
    alt_links = "\n".join(
        f'  <link rel="alternate" hreflang="{HREFLANG[c]}" href="{abs_url(p)}" />' for c, p in alternates.items()
    )
    alt_links += f'\n  <link rel="alternate" hreflang="x-default" href="{abs_url(alternates["en"])}" />'
    og_alt = "\n".join(
        f'  <meta property="og:locale:alternate" content="{OG_LOCALE[c]}" />' for c in alternates if c != lang
    )
    alt_json = json.dumps({c: pre + p for c, p in alternates.items()}, ensure_ascii=False)
    e = lambda s: html.escape(s, quote=True)
    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
  <meta name="author" content="Essaouira Wing Foil School" />
  <meta name="theme-color" content="#031A2B" />
  <meta name="page-lang" content="{lang}" />
  <link rel="canonical" href="{abs_url(path)}" />
{alt_links}
  <meta property="og:type" content="{og_type}" />
  <meta property="og:site_name" content="Essaouira Wing Foil School" />
  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(desc)}" />
  <meta property="og:url" content="{abs_url(path)}" />
  <meta property="og:image" content="{abs_url(image)}" />
  <meta property="og:image:alt" content="{e(image_alt)}" />
  <meta property="og:locale" content="{OG_LOCALE[lang]}" />
{og_alt}
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{e(title)}" />
  <meta name="twitter:description" content="{e(desc)}" />
  <meta name="twitter:image" content="{abs_url(image)}" />
  <link rel="icon" type="image/png" href="{pre}favicon.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="{pre}apple-touch-icon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700;800&family=Barlow+Condensed:wght@600;700;800&display=swap" rel="stylesheet" />
  <style>{STYLE}</style>
  <script type="application/json" id="lang-alternates">{alt_json}</script>
  <script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
  <link rel="stylesheet" href="{pre}assets/css/tailwind.css" />
</head>
"""


def header(lang, pre):
    u = UI[lang]
    blog_href = pre + rel_path(lang, "index")
    links = [pre + main_path(lang, k) for k in ("home", "lessons", "rental", "packages", "surf", "kite")] + [blog_href, pre + main_path(lang, "contact")]
    current = ' class="text-gold" aria-current="page"'
    desk = "\n".join(
        f'        <li><a href="{h}"{current if i == 6 else " class=" + chr(34) + "hover:text-gold" + chr(34)}>{html.escape(n)}</a></li>'
        for i, (n, h) in enumerate(zip(u["nav"], links))
    )
    mob = "\n".join(
        f'        <li><a href="{h}" class="block py-3{" border-b border-white/10" if i < 7 else ""}{" text-gold" if i == 6 else ""}">{html.escape(n)}</a></li>'
        for i, (n, h) in enumerate(zip(u["nav"], links))
    )
    return f"""<body class="bg-[#F7FBFC] font-sans text-ink antialiased">
  <a href="#main" class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-[70] focus:rounded focus:bg-gold focus:px-4 focus:py-2 focus:text-white">{u["skip"]}</a>
  <header class="fixed inset-x-0 top-0 z-50 bg-ink/90 backdrop-blur-xl shadow-lg">
    <nav class="mx-auto flex max-w-7xl items-center justify-between px-5 py-4 lg:px-8" aria-label="Main navigation">
      <a href="{pre}{main_path(lang, 'home')}" class="flex items-center gap-3 text-white"><img src="{pre}assets/logo-white.png" alt="Essaouira Wing Foil School" class="h-12 w-auto" /><span class="notranslate hidden text-xs font-semibold leading-tight tracking-[0.22em] sm:inline">ESSAOUIRA<br />WING FOIL SCHOOL</span></a>
      <ul class="hidden items-center gap-5 text-[13px] font-medium text-white/85 xl:flex 2xl:text-sm">
{desk}
      </ul>
      <div class="flex items-center gap-3">
        <div data-lang-switcher class="min-h-[44px] min-w-[92px]"></div>
        <a href="{pre}{main_path(lang, 'contact')}" class="hidden rounded-lg bg-gold px-6 py-2.5 text-sm font-semibold text-white hover:bg-gold-dark sm:inline-block">{u["book_now"]}</a>
        <button id="menu-toggle" type="button" class="inline-flex h-11 w-11 items-center justify-center rounded-full text-white glass xl:hidden" aria-label="Menu" aria-controls="mobile-menu"><svg class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" d="M4 7h16M4 12h16M4 17h16"/></svg></button>
      </div>
    </nav>
    <div id="mobile-menu" class="hidden border-t border-white/10 bg-ink/95 xl:hidden">
      <ul class="flex flex-col px-5 py-4 text-base font-medium text-white">
{mob}
      </ul>
    </div>
  </header>
"""


def cta_and_footer(lang, pre):
    u = UI[lang]
    return f"""    <section class="relative overflow-hidden py-20 text-white lg:py-24" aria-labelledby="ready-title">
      <img src="{pre}assets/hero-wingfoil-3.jpg" alt="" class="absolute inset-0 h-full w-full object-cover" loading="lazy" aria-hidden="true" />
      <div class="absolute inset-0 bg-gradient-to-r from-ink/95 via-[#034358]/80 to-ink/90" aria-hidden="true"></div>
      <div class="relative mx-auto grid max-w-7xl items-center gap-10 px-5 lg:grid-cols-[1.4fr_1fr] lg:px-8">
        <div>
          <p class="text-xs font-extrabold uppercase tracking-[0.16em] text-gold">{u["cta_kicker"]}</p>
          <h2 id="ready-title" class="mt-4 font-display text-4xl sm:text-5xl">{u["cta_title"]}</h2>
          <p class="mt-5 max-w-2xl text-lg text-white/80">{u["cta_text"]}</p>
        </div>
        <div class="flex flex-col gap-4 sm:flex-row lg:flex-col lg:items-end">
          <a href="{pre}{main_path(lang, 'contact')}" class="rounded-lg bg-gold px-8 py-4 text-center font-bold text-white shadow-lg shadow-gold/30 transition hover:bg-gold-dark">{u["cta_book"]}</a>
          <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="rounded-lg border border-white/40 px-8 py-4 text-center font-bold text-white transition hover:border-white hover:bg-white/10">{u["cta_wa"]}</a>
        </div>
      </div>
    </section>
  </main>

  <footer class="border-t border-white/10 bg-ink py-12 text-white/70">
    <div class="mx-auto grid max-w-7xl grid-cols-1 items-center gap-6 px-5 text-center text-sm sm:grid-cols-3 sm:text-left lg:px-8">
      <p>{u["footer"]}</p>
      <div class="mx-auto inline-flex items-center gap-3 rounded-full border border-white/15 bg-white/5 py-2 pl-2 pr-5 text-sm text-white/85 shadow-lg transition hover:border-gold/50">
        <img src="{pre}assets/logos/the-hunter.jpg" alt="The Hunter" width="44" height="44" loading="lazy" class="h-11 w-11 rounded-full object-cover ring-2 ring-gold" />
        <span>{u["created"]} <strong class="notranslate text-base font-extrabold tracking-wide text-gold">The Hunter</strong></span>
      </div>
      <a href="{pre}{main_path(lang, 'contact')}" class="font-semibold text-gold hover:underline sm:text-right">{u["ask"]}</a>
    </div>
  </footer>
  <script>document.getElementById('menu-toggle').addEventListener('click',()=>document.getElementById('mobile-menu').classList.toggle('hidden'));</script>
  <script src="{pre}assets/js/lang.js" defer></script>
</body>
</html>
"""


def card(art, lang, pre, heading="h2"):
    d = art["langs"][lang]
    href = pre + rel_path(lang, "post", d["slug"])
    return f"""        <article class="group flex flex-col overflow-hidden rounded-2xl bg-white shadow-[0_14px_36px_rgba(3,26,43,0.08)] ring-1 ring-ink/5 transition hover:-translate-y-1 hover:shadow-[0_22px_50px_rgba(3,26,43,0.14)]">
          <a href="{href}" class="relative block aspect-[16/10] overflow-hidden" tabindex="-1" aria-hidden="true">
            <img src="{pre}{art["image"]}" alt="{html.escape(d["image_alt"])}" loading="lazy" class="h-full w-full object-cover transition duration-500 group-hover:scale-105" />
            <span class="absolute left-4 top-4 rounded-full bg-gold px-3 py-1 text-[11px] font-extrabold uppercase tracking-[0.14em] text-white shadow">{html.escape(d["category"])}</span>
          </a>
          <div class="flex flex-1 flex-col p-7">
            <p class="text-xs font-semibold text-ink/50"><time datetime="{art["date"]}">{fmt_date(art["date"], lang)}</time> · {UI[lang]["min_read"].format(n=reading_minutes(d["body"], lang))}</p>
            <{heading} class="mt-3 font-display text-2xl font-semibold"><a href="{href}" class="hover:text-ocean">{html.escape(d["title"])}</a></{heading}>
            <p class="mt-3 flex-1 text-sm leading-relaxed text-ink/75">{html.escape(d["description"])}</p>
            <a href="{href}" class="mt-6 text-sm font-bold text-ocean hover:text-gold">{UI[lang]["read"]} →</a>
          </div>
        </article>"""


ORG = {"@type": "Organization", "name": "Essaouira Wing Foil School", "url": SITE + "/",
       "logo": {"@type": "ImageObject", "url": SITE + "/assets/logo.jpg"}}


def build_index(arts, lang):
    u = UI[lang]
    path = rel_path(lang, "index")
    pre = depth_prefix(path)
    alternates = {c: rel_path(c, "index") for c in LANG_CODES}
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Blog", "name": u["h1"], "description": u["index_desc"], "url": abs_url(path),
             "inLanguage": HREFLANG[lang], "publisher": ORG,
             "blogPost": [{"@type": "BlogPosting", "headline": a["langs"][lang]["title"],
                           "url": abs_url(rel_path(lang, "post", a["langs"][lang]["slug"])),
                           "datePublished": a["date"]} for a in arts]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": u["nav"][0], "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": u["nav"][6], "item": abs_url(path)}]},
        ],
    }
    cards = "\n".join(card(a, lang, pre) for a in arts)
    page = head(lang, u["index_title"], u["index_desc"], path, alternates, arts[0]["image"],
                arts[0]["langs"][lang]["image_alt"], "website", jsonld)
    page += header(lang, pre)
    page += f"""
  <main id="main" class="pt-24">
    <section class="relative overflow-hidden bg-ink py-20 text-white">
      <div class="pointer-events-none absolute -right-24 -top-24 h-96 w-96 rounded-full bg-gold/20 blur-3xl" aria-hidden="true"></div>
      <div class="relative mx-auto max-w-7xl px-5 lg:px-8">
        <nav aria-label="Breadcrumb" class="text-xs font-bold uppercase tracking-[0.16em] text-white/60"><a href="{pre}index.html" class="hover:text-gold">{u["nav"][0]}</a> <span class="mx-2 text-gold">/</span> <span class="text-white">{u["nav"][6]}</span></nav>
        <p class="mt-6 text-xs font-extrabold uppercase tracking-[0.16em] text-gold">{u["kicker"]}</p>
        <h1 class="mt-4 max-w-4xl font-display text-4xl font-semibold sm:text-6xl">{u["h1"]}</h1>
        <p class="mt-5 max-w-2xl text-lg text-white/80">{u["intro"]}</p>
      </div>
    </section>

    <section class="bg-ocean-light/50 py-20">
      <div class="mx-auto grid max-w-7xl gap-8 px-5 md:grid-cols-2 lg:grid-cols-3 lg:px-8">
{cards}
      </div>
    </section>

"""
    page += cta_and_footer(lang, pre)
    return path, page


def build_post(art, arts, lang, by_id):
    u = UI[lang]
    d = art["langs"][lang]
    path = rel_path(lang, "post", d["slug"])
    pre = depth_prefix(path)
    alternates = {c: rel_path(c, "post", art["langs"][c]["slug"]) for c in LANG_CODES}
    ctx = {"lang": lang, "prefix": pre, "by_id": by_id}
    body_html, toc = render_body(d["body"], ctx)
    minutes = reading_minutes(d["body"], lang)
    index_path = rel_path(lang, "index")
    modified = art.get("updated", art["date"])
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "BlogPosting", "headline": d["title"], "description": d["description"],
             "image": [abs_url(art["image"])], "datePublished": art["date"], "dateModified": modified,
             "inLanguage": HREFLANG[lang], "author": ORG, "publisher": ORG,
             "mainEntityOfPage": {"@type": "WebPage", "@id": abs_url(path)},
             "articleSection": d["category"], "timeRequired": f"PT{minutes}M"},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": u["nav"][0], "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": u["nav"][6], "item": abs_url(index_path)},
                {"@type": "ListItem", "position": 3, "name": d["title"], "item": abs_url(path)}]},
        ],
    }
    toc_html = "".join(f'<li><a href="#{a}" class="block py-1.5 text-ink/70 hover:text-gold">{html.escape(t)}</a></li>' for a, t in toc)
    related = [a for a in arts if a is not art][:3]
    related_html = "\n".join(card(a, lang, pre, heading="h3") for a in related)
    page = head(lang, d["title"], d["description"], path, alternates, art["image"], d["image_alt"], "article", jsonld)
    page = page.replace("</head>", f'  <meta property="article:published_time" content="{art["date"]}" />\n  <meta property="article:modified_time" content="{modified}" />\n  <meta property="article:section" content="{html.escape(d["category"])}" />\n</head>')
    page += header(lang, pre)
    page += f"""
  <main id="main" class="pt-20">
    <article>
      <header class="relative overflow-hidden text-white">
        <img src="{pre}{art["image"]}" alt="{html.escape(d["image_alt"])}" class="absolute inset-0 h-full w-full object-cover" fetchpriority="high" />
        <div class="absolute inset-0 bg-gradient-to-t from-ink via-ink/75 to-ink/40" aria-hidden="true"></div>
        <div class="relative mx-auto max-w-4xl px-5 pb-16 pt-24 lg:px-8 lg:pb-20 lg:pt-32">
          <nav aria-label="Breadcrumb" class="text-xs font-bold uppercase tracking-[0.16em] text-white/70"><a href="{pre}index.html" class="hover:text-gold">{u["nav"][0]}</a> <span class="mx-2 text-gold">/</span> <a href="{pre}{index_path}" class="hover:text-gold">{u["nav"][6]}</a></nav>
          <p class="mt-6 inline-block rounded-full bg-gold px-4 py-1.5 text-xs font-extrabold uppercase tracking-[0.14em]">{html.escape(d["category"])}</p>
          <h1 class="mt-5 font-display text-4xl font-semibold sm:text-6xl">{html.escape(d["title"])}</h1>
          <p class="mt-5 max-w-3xl text-lg text-white/85">{html.escape(d["description"])}</p>
          <p class="mt-6 text-sm font-semibold text-white/70">{u["by"]} · <time datetime="{art["date"]}">{fmt_date(art["date"], lang)}</time> · {u["min_read"].format(n=minutes)}</p>
        </div>
      </header>

      <div class="mx-auto grid max-w-7xl gap-12 px-5 py-16 lg:grid-cols-[1fr_320px] lg:px-8 lg:py-20">
        <div class="prose-blog min-w-0 max-w-3xl">
{body_html}
        </div>
        <aside class="space-y-6 lg:sticky lg:top-28 lg:self-start">
          <nav aria-label="{u["toc"]}" class="rounded-2xl bg-white p-6 shadow-[0_14px_36px_rgba(3,26,43,0.08)] ring-1 ring-ink/5">
            <p class="text-xs font-extrabold uppercase tracking-[0.16em] text-gold">{u["toc"]}</p>
            <ol class="mt-3 text-sm font-semibold">{toc_html}</ol>
          </nav>
          <div class="rounded-2xl bg-ink p-6 text-white shadow-xl">
            <p class="font-display text-2xl">{u["side_title"]}</p>
            <p class="mt-3 text-sm text-white/75">{u["side_text"]}</p>
            <a href="{pre}wing-foil-lessons.html" class="mt-5 block rounded-lg bg-gold px-5 py-3 text-center text-sm font-bold text-white hover:bg-gold-dark">{u["side_btn"]}</a>
            <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="mt-3 block rounded-lg border border-white/30 px-5 py-3 text-center text-sm font-bold hover:bg-white/10">{u["cta_wa"]}</a>
          </div>
        </aside>
      </div>
    </article>

    <section class="bg-ocean-light/50 py-20" aria-labelledby="related-title">
      <div class="mx-auto max-w-7xl px-5 lg:px-8">
        <div class="flex flex-wrap items-end justify-between gap-4">
          <h2 id="related-title" class="font-display text-4xl">{u["related"]}</h2>
          <a href="{pre}{index_path}" class="text-sm font-bold text-ocean hover:text-gold">{u["back"]}</a>
        </div>
        <div class="mt-10 grid gap-8 md:grid-cols-2 lg:grid-cols-3">
{related_html}
        </div>
      </div>
    </section>

"""
    page += cta_and_footer(lang, pre)
    return path, page


# ---------------------------------------------------------------- sitemap
def build_sitemap(arts):
    urls = []
    for key in PAGES:
        langs = [c for c in LANG_CODES if c == "en" or (ROOT / main_path(c, key)).exists() and main_path(c, key) != main_path("en", key)]
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{HREFLANG[c]}" href="{main_url(SITE, c, key)}"/>' for c in langs)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{main_url(SITE, "en", key)}"/>' if len(langs) > 1 else ""
        for c in langs:
            urls.append(f"  <url><loc>{main_url(SITE, c, key)}</loc><lastmod>{TODAY}</lastmod>{alts if len(langs) > 1 else ''}</url>")

    def group(paths, lastmod):
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{HREFLANG[c]}" href="{abs_url(p)}"/>' for c, p in paths.items())
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{abs_url(paths["en"])}"/>'
        for p in paths.values():
            urls.append(f"  <url><loc>{abs_url(p)}</loc><lastmod>{lastmod}</lastmod>{alts}</url>")

    group({c: rel_path(c, "index") for c in LANG_CODES}, TODAY)
    for a in arts:
        group({c: rel_path(c, "post", a["langs"][c]["slug"]) for c in LANG_CODES}, a.get("updated", a["date"]))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(urls) + "\n</urlset>\n")


def main():
    arts = load_articles()
    by_id = {a["id"]: a for a in arts}
    count = 0
    for lang in LANG_CODES:
        outputs = [build_index(arts, lang)] + [build_post(a, arts, lang, by_id) for a in arts]
        for path, page in outputs:
            f = ROOT / path
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(page, encoding="utf-8")
            count += 1
    (ROOT / "sitemap.xml").write_text(build_sitemap(arts), encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /scripts/\nDisallow: /content/\n\nUser-agent: GPTBot\nAllow: /\n\nUser-agent: ChatGPT-User\nAllow: /\n\nUser-agent: ClaudeBot\nAllow: /\n\nUser-agent: PerplexityBot\nAllow: /\n\nUser-agent: Google-Extended\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print(f"{len(arts)} articles x {len(LANG_CODES)} languages -> {count} pages, sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
