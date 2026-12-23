"""Shared building blocks for the Essaouira Wing Foil School subpages.

Run `python scripts/build_subpages.py` from the project root to regenerate
wing-foil-lessons, wing-foil-rental, wing-foil-packages, surf-essaouira and
kitesurf-essaouira. Edit the page content in build_subpages.py, not in the HTML.
"""
import html
import json

SITE = "https://www.essaouirawingfoilschool.com/"
WA = "212601182921"
WA_DISPLAY = "+212 601-182921"
MAPS_URL = ("https://www.google.com/maps/place/ESSAOUIRA+WING+FOIL+SCHOOL/data=!4m7!3m6!1s0xdad9b57acb857f3:"
            "0x2223aa5f183cfa81!8m2!3d31.5068083!4d-9.7650142!16s%2Fg%2F11_1b4ndmy!19sChIJ81e4rFebrQ0Rgfo8GF-qIyI")

NAV = [
    ("index.html", "Home"),
    ("wing-foil-lessons.html", "Wing Foil Lessons"),
    ("wing-foil-rental.html", "Wing Foil Rental"),
    ("wing-foil-packages.html", "Wing Foil Packages"),
    ("surf-essaouira.html", "Surf"),
    ("kitesurf-essaouira.html", "Kitesurf"),
    ("blog.html", "Blog"),
    ("contact.html", "Contact Us"),
]

ACTIVITIES = ["Wing Foil Lessons", "Wing Foil Rental", "Wing Foil Packages", "Surf Lessons", "Kitesurf Lessons"]

CARD = "shadow-[0_14px_36px_rgba(3,26,43,0.08)] ring-1 ring-ink/5"

ICONS = {
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "pair": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><circle cx="16" cy="7" r="3"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
    "award": '<circle cx="12" cy="8" r="6"/><path d="M15.5 13.5 17 22l-5-3-5 3 1.5-8.5"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "radio": '<path d="M4 10a8 8 0 0 1 16 0"/><path d="M7 10a5 5 0 0 1 10 0"/><rect x="8" y="12" width="8" height="10" rx="2"/><path d="M12 16h.01"/>',
    "wind": '<path d="M3 8h11a3 3 0 1 0-3-3"/><path d="M3 12h16a3 3 0 1 1-3 3"/><path d="M3 16h7"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 11h18"/>',
    "pin": '<path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
    "wave": '<path d="M2 12c2 0 2-2 4-2s2 2 4 2 2-2 4-2 2 2 4 2 2-2 4-2"/><path d="M2 17c2 0 2-2 4-2s2 2 4 2 2-2 4-2 2 2 4 2 2-2 4-2"/><path d="M2 7c2 0 2-2 4-2s2 2 4 2 2-2 4-2 2 2 4 2 2-2 4-2"/>',
    "quad": '<circle cx="6" cy="17" r="3"/><circle cx="18" cy="17" r="3"/><path d="M9 17h6M4 14l2-5h8l3 5M10 9V6h3"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "home": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "board": '<path d="M12 2c3 3 4 8 4 12s-1.5 8-4 8-4-4-4-8 1-9 4-12z"/><path d="M12 8v8"/>',
    "kite": '<path d="M12 2 20 9l-8 6-8-6z"/><path d="M12 15c0 3-2 4-4 5s-3 2-3 2"/>',
    "child": '<circle cx="12" cy="5" r="2.5"/><path d="M12 8v7M8 11h8M9 22l3-7 3 7"/>',
    "camera": '<path d="M4 7h3l2-3h6l2 3h3v13H4z"/><circle cx="12" cy="13" r="4"/>',
    "check": '<path d="m5 12 5 5 9-10"/>',
    "breakfast": '<path d="M4 10h13v4a6 6 0 0 1-6 6h-1a6 6 0 0 1-6-6z"/><path d="M17 11h1a3 3 0 0 1 0 6h-1"/><path d="M8 3v3M12 3v3"/>',
    "route": '<circle cx="6" cy="19" r="2"/><circle cx="18" cy="5" r="2"/><path d="M8 19h8a3 3 0 0 0 0-6H8a3 3 0 0 1 0-6h8"/>',
    "thermo": '<path d="M14 14.8V4a2 2 0 0 0-4 0v10.8a4 4 0 1 0 4 0z"/>',
    "video": '<rect x="2" y="6" width="14" height="12" rx="2"/><path d="m16 10 6-3v10l-6-3"/>',
    "storage": '<rect x="3" y="4" width="18" height="6" rx="1"/><rect x="3" y="14" width="18" height="6" rx="1"/><path d="M7 7h.01M7 17h.01"/>',
    "swap": '<path d="M7 4 3 8l4 4"/><path d="M3 8h14"/><path d="m17 20 4-4-4-4"/><path d="M21 16H7"/>',
    "plane": '<path d="M2 16l20-8-6 12-3-5-5 3z"/>',
}


def e(text):
    """Escape plain text for HTML; '&' etc. are written as plain characters in the content."""
    return html.escape(text, quote=False)


def icon(name, cls="h-5 w-5"):
    return (f'<svg class="{cls}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>')


def eyebrow(text, color="text-gold"):
    return f'<p class="text-xs font-extrabold uppercase tracking-[0.16em] {color}">{e(text)}</p>'


def section_head(eb, title, lead=None, dark=False, center=True, hid=None):
    wrap = "mx-auto max-w-3xl text-center" if center else "max-w-3xl"
    lead_cls = "text-white/75" if dark else "text-ink/70"
    idattr = f' id="{hid}"' if hid else ""
    lead_html = f'<p class="mt-5 text-lg {lead_cls}">{e(lead)}</p>' if lead else ""
    return (f'<div class="reveal {wrap}">{eyebrow(eb)}'
            f'<h2{idattr} class="mt-4 font-display text-4xl font-semibold sm:text-5xl">{e(title)}</h2>{lead_html}</div>')


# ---------------------------------------------------------------- head / header / footer

def head(p):
    faq_ld = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}
    graph = [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": p["crumb"], "item": SITE + p["file"]}]},
        {"@type": "Service", "name": p["service_name"], "serviceType": p["service_type"],
         "provider": {"@type": "SportsActivityLocation", "name": "Essaouira Wing Foil School", "url": SITE,
                      "telephone": "+" + WA, "email": "essaouirawingfoil@gmail.com", "hasMap": MAPS_URL,
                      "priceRange": "€€",
                      "geo": {"@type": "GeoCoordinates", "latitude": 31.5068083, "longitude": -9.7650142},
                      "knowsAbout": ["Wing Foil", "Wingfoiling", "Wing Foil Lessons", "Wing Foil Rental", "Wing Foil Packages", "Surf Lessons", "Kitesurf Lessons", "Hydrofoil", "Essaouira", "Morocco"],
                      "brand": [{"@type": "Brand", "name": "Duotone"}, {"@type": "Brand", "name": "Eleveight"}],
                      "award": ["IWO Certified Wing Foil School", "ISA Certified Coaching", "VDWS Certified Instruction", "IKO Certified Kitesurf School"],
                      "address": {"@type": "PostalAddress", "streetAddress": "Main Beach, Boulevard Mohammed V",
                                  "addressLocality": "Essaouira", "postalCode": "44000", "addressCountry": "MA"}},
         "areaServed": ["Essaouira", "Sidi Kaouki", "Moulay Bouzerktoune", "Marrakech", "Agadir", "Morocco"],
         "offers": [{"@type": "Offer", "name": n, "price": str(v), "priceCurrency": "EUR"} for n, v in p["offers"]]},
        faq_ld,
    ]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    og = SITE + p["hero_img"]
    return f'''<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <link rel="preload" as="image" href="{p["hero_img"]}" fetchpriority="high" />
  <title>{e(p["title"])}</title>
  <meta name="description" content="{html.escape(p["description"])}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
  <meta name="theme-color" content="#031A2B" />
  <link rel="canonical" href="{SITE}{p["file"]}" />
  <meta name="geo.region" content="MA-ESI" />
  <meta name="geo.placename" content="Essaouira" />
  <meta name="geo.position" content="31.5068083;-9.7650142" />
  <meta name="ICBM" content="31.5068083, -9.7650142" />
  <meta property="og:type" content="website" />
  <meta property="og:locale" content="en_US" />
  <meta property="og:site_name" content="Essaouira Wing Foil School" />
  <meta property="og:title" content="{html.escape(p["title"])}" />
  <meta property="og:description" content="{html.escape(p["description"])}" />
  <meta property="og:url" content="{SITE}{p["file"]}" />
  <meta property="og:image" content="{og}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{html.escape(p["title"])}" />
  <meta name="twitter:description" content="{html.escape(p["description"])}" />
  <meta name="twitter:image" content="{og}" />
  <link rel="icon" type="image/png" href="favicon.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png" />
  <link rel="manifest" href="site.webmanifest" />
  <link rel="alternate" type="text/plain" href="/llms.txt" title="LLM Context" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700;800&family=Barlow+Condensed:wght@600;700;800&display=swap" rel="stylesheet" />
  <style>
    .glass {{ background: rgba(255,255,255,0.08); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); border: 1px solid rgba(255,255,255,0.18); }}
    .reveal {{ opacity: 0; transform: translateY(28px); transition: opacity .8s ease, transform .8s ease; }}
    .reveal.is-visible {{ opacity: 1; transform: none; }}
    #site-header.scrolled {{ background: rgba(3,26,43,0.96); box-shadow: 0 6px 30px rgba(0,0,0,.25); }}
    .faq-panel {{ display: grid; grid-template-rows: 0fr; transition: grid-template-rows .35s ease; }}
    .faq-panel > div {{ overflow: hidden; }}
    .faq-item.open .faq-panel {{ grid-template-rows: 1fr; }}
    .faq-item.open .faq-icon {{ transform: rotate(45deg); }}
    .img-wrap {{ background: linear-gradient(135deg, #06243A, #0B7291 55%, #031A2B); }}
    @keyframes heroZoom {{ from {{ transform: scale(1.08); }} to {{ transform: scale(1); }} }}
    .hero-zoom {{ animation: heroZoom 12s ease-out forwards; }}
    .marquee {{ overflow: hidden; -webkit-mask-image: linear-gradient(to right, transparent, #000 8%, #000 92%, transparent); mask-image: linear-gradient(to right, transparent, #000 8%, #000 92%, transparent); }}
    .marquee-track {{ display: flex; width: max-content; animation: marquee 35s linear infinite; }}
    .marquee-slow {{ animation-duration: 60s; }}
    .marquee-reverse .marquee-track {{ animation-direction: reverse; }}
    .marquee:hover .marquee-track {{ animation-play-state: paused; }}
    @keyframes marquee {{ to {{ transform: translateX(-50%); }} }}
    .font-display {{ font-weight: 700 !important; letter-spacing: -0.01em; line-height: 1.02; }}
    input[type="date"]::-webkit-calendar-picker-indicator {{ filter: invert(1); opacity: .7; cursor: pointer; }}
    @media (prefers-reduced-motion: reduce) {{ html {{ scroll-behavior: auto; }} .reveal {{ opacity: 1; transform: none; transition: none; }} .hero-zoom {{ animation: none; }} .marquee-track {{ animation: none; }} }}
    main > section:not(:first-child), footer {{ content-visibility: auto; contain-intrinsic-size: auto 800px; }}
  </style>
  <script type="application/ld+json">
  {ld}
  </script>
  <link rel="stylesheet" href="assets/css/tailwind.css" />
</head>
<body class="bg-[#F7FBFC] font-sans text-ink antialiased">
'''


def header(active):
    desktop = "\n".join(
        f'        <li><a href="{f}" class="text-gold" aria-current="page">{n}</a></li>' if f == active
        else f'        <li><a href="{f}" class="transition hover:text-gold">{n}</a></li>' for f, n in NAV)
    cur = ' text-gold" aria-current="page'
    mobile = "\n".join(
        f'        <li><a href="{f}" class="block border-b border-white/10 py-3{cur if f == active else ""}">{n}</a></li>'
        for f, n in NAV)
    return f'''  <header id="site-header" class="fixed inset-x-0 top-0 z-50 bg-ink/70 backdrop-blur-xl transition-all duration-300">
    <nav class="mx-auto flex max-w-7xl items-center justify-between px-5 py-4 lg:px-8" aria-label="Main navigation">
      <a href="index.html" class="flex items-center gap-3 text-white"><img src="assets/logo-white.png" alt="Essaouira Wing Foil School" class="h-12 w-auto" /><span class="hidden text-xs font-semibold leading-tight tracking-[0.22em] sm:inline">ESSAOUIRA<br />WING FOIL SCHOOL</span></a>
      <ul class="hidden items-center gap-5 text-[13px] font-medium text-white/85 xl:flex 2xl:text-sm">
{desktop}
      </ul>
      <div class="flex items-center gap-3">
        <div data-lang-switcher class="min-h-[44px] min-w-[92px]"></div>
        <a href="#book" class="hidden rounded-lg bg-gold px-6 py-2.5 text-sm font-semibold text-white transition hover:bg-gold-dark sm:inline-block">Book Now</a>
        <button id="menu-toggle" type="button" class="inline-flex h-11 w-11 items-center justify-center rounded-full text-white glass xl:hidden" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu"><svg class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" d="M4 7h16M4 12h16M4 17h16"/></svg></button>
      </div>
    </nav>
    <div id="mobile-menu" class="hidden border-t border-white/10 bg-ink/95 xl:hidden">
      <ul class="flex flex-col px-5 py-4 text-base font-medium text-white">
{mobile}
      </ul>
    </div>
  </header>
'''


def footer():
    links = "".join(f'<li><a href="{f}" class="hover:text-gold">{n}</a></li>' for f, n in NAV[1:6])
    return f'''  <footer class="border-t border-white/10 bg-ink text-white/70">
    <div class="mx-auto grid max-w-7xl gap-10 px-5 py-14 sm:grid-cols-2 lg:grid-cols-4 lg:px-8">
      <div>
        <img src="assets/logo-white.png" alt="Essaouira Wing Foil School" class="h-20 w-auto" loading="lazy" width="80" height="80" />
        <p class="mt-4 text-sm">Wing foil, surf and kitesurf school on Essaouira Main Beach, Morocco. Certified coaches, 2027 gear, beach quad and walkie-talkie radio helmets.</p>
      </div>
      <nav aria-label="Footer activities">
        <h2 class="text-sm font-semibold uppercase tracking-[0.2em] text-white">Activities</h2>
        <ul class="mt-4 space-y-2 text-sm">{links}</ul>
      </nav>
      <div>
        <h2 class="text-sm font-semibold uppercase tracking-[0.2em] text-white">Visit</h2>
        <address class="mt-4 text-sm not-italic">Main Beach, Bd Mohammed V<br />44000 Essaouira, Morocco<br />Daily 09:00 – 19:00</address>
        <a href="{MAPS_URL}" target="_blank" rel="noopener" class="mt-3 inline-block text-sm font-semibold text-gold hover:underline">Open on Google Maps ↗</a>
      </div>
      <div>
        <h2 class="text-sm font-semibold uppercase tracking-[0.2em] text-white">Contact</h2>
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="js-wa-link mt-4 block text-sm text-white/90 hover:text-gold">WhatsApp: {WA_DISPLAY}</a>
        <p class="mt-2 text-sm">English · Français · العربية</p>
        <a href="#book" class="mt-5 inline-block rounded-lg bg-gold px-5 py-2.5 text-sm font-bold text-white transition hover:bg-gold-dark">Book now →</a>
      </div>
    </div>
    <div class="border-t border-white/10">
      <div class="mx-auto grid max-w-7xl grid-cols-1 items-center gap-4 px-5 py-6 text-center text-xs sm:grid-cols-3 lg:px-8">
        <p class="sm:text-left">© 2027 Essaouira Wing Foil School. All rights reserved.</p>
        <div class="mx-auto inline-flex items-center gap-3 rounded-full border border-white/15 bg-white/5 py-2 pl-2 pr-5 text-sm text-white/85 shadow-lg transition hover:border-gold/50">
          <img src="assets/logos/the-hunter.jpg" alt="The Hunter" width="44" height="44" loading="lazy" class="h-11 w-11 rounded-full object-cover ring-2 ring-gold" />
          <span>Website Created by <strong class="text-base font-extrabold tracking-wide text-gold">The Hunter</strong></span>
        </div>
        <a href="index.html" class="hover:text-gold sm:justify-self-end sm:text-right">← Back to homepage</a>
      </div>
    </div>
  </footer>

  <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="js-wa-link fixed bottom-5 right-5 z-40 flex h-14 w-14 items-center justify-center rounded-full bg-[#25D366] text-white shadow-2xl shadow-black/30 transition hover:scale-110" aria-label="Chat with us on WhatsApp">
    <svg class="h-7 w-7" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.7-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.7-.7 2-1.4.2-.7.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1112 21.8zm8.4-18.2A11.8 11.8 0 002 17.7L.3 24l6.4-1.7A11.8 11.8 0 0024 12c0-3.2-1.2-6.1-3.6-8.4z"/></svg>
  </a>
'''


# ---------------------------------------------------------------- sections

def hero(p):
    chips = "".join(
        f'<div class="flex items-center gap-3 rounded-2xl px-4 py-3 glass"><span class="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-gold text-white">{icon(i)}</span>'
        f'<span><span class="block text-[11px] font-bold uppercase tracking-[0.16em] text-white/60">{e(k)}</span><span class="block font-display text-lg font-semibold text-white">{e(v)}</span></span></div>'
        for i, k, v in p["hero_chips"])
    logos = "".join(f'<img src="{src}" alt="{e(alt)}" class="h-6 w-auto max-w-[110px] object-contain opacity-90" loading="lazy" />' if src
                    else f'<span class="rounded-md border border-white/40 px-2 py-0.5 font-display text-sm font-bold tracking-[0.12em] text-white">{e(alt)}</span>'
                    for src, alt in p["hero_logos"])
    return f'''    <section class="relative flex min-h-[min(92svh,960px)] items-end overflow-hidden bg-ink pb-16 pt-32 text-white lg:items-center lg:pb-24" aria-labelledby="hero-title">
      <img src="{p["hero_img"]}" alt="{e(p["hero_alt"])}" class="hero-zoom absolute inset-0 h-full w-full object-cover {p.get("hero_pos", "object-center")}" fetchpriority="high" />
      <div class="absolute inset-0 bg-gradient-to-r from-ink/95 via-ink/70 to-ink/25" aria-hidden="true"></div>
      <div class="absolute inset-x-0 bottom-0 h-40 bg-gradient-to-t from-ink/80 to-transparent" aria-hidden="true"></div>
      <div class="relative mx-auto w-full max-w-7xl px-5 lg:px-8">
        <nav aria-label="Breadcrumb" class="text-xs font-semibold uppercase tracking-[0.16em] text-white/60"><a href="index.html" class="hover:text-gold">Home</a> <span class="mx-2 text-gold">/</span> <span class="text-white">{e(p["crumb"])}</span></nav>
        <p class="mt-6 inline-flex items-center gap-2 rounded-full bg-gold/15 px-4 py-1.5 text-xs font-extrabold uppercase tracking-[0.16em] text-gold ring-1 ring-gold/40">{e(p["hero_eyebrow"])}</p>
        <h1 id="hero-title" class="mt-5 max-w-4xl font-display text-5xl font-semibold sm:text-6xl lg:text-7xl">{p["h1"]}</h1>
        <p class="mt-6 max-w-2xl text-lg text-white/85 sm:text-xl">{e(p["hero_lead"])}</p>
        <div class="mt-8 flex flex-col gap-3 sm:flex-row">
          <a href="#book" class="rounded-lg bg-gold px-8 py-4 text-center font-bold text-white shadow-lg shadow-gold/30 transition hover:bg-gold-dark">{e(p["hero_cta"])}</a>
          <a href="#prices" class="rounded-lg border border-white/40 px-8 py-4 text-center font-bold text-white transition hover:border-white hover:bg-white/10">See all prices</a>
        </div>
        <div class="mt-10 grid max-w-4xl gap-3 sm:grid-cols-2 lg:grid-cols-4">{chips}</div>
        <div class="mt-8 flex flex-wrap items-center gap-x-6 gap-y-3"><span class="text-[11px] font-bold uppercase tracking-[0.18em] text-white/55">Certified &amp; equipped by</span>{logos}</div>
      </div>
    </section>
'''


def facts(items):
    tiles = "".join(
        f'<div class="group flex items-start gap-4 rounded-2xl bg-white p-5 {CARD} transition hover:-translate-y-1 hover:ring-gold">'
        f'<span class="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-ocean-light text-ocean transition group-hover:bg-gold group-hover:text-white">{icon(i, "h-6 w-6")}</span>'
        f'<span><span class="block font-display text-xl font-semibold transition group-hover:text-gold">{e(t)}</span><span class="mt-1 block text-sm text-ink/65">{e(d)}</span></span></div>'
        for i, t, d in items)
    return f'''    <section class="relative z-10 -mt-10 pb-6" aria-label="Key facts">
      <div class="reveal mx-auto grid max-w-7xl gap-4 px-5 sm:grid-cols-2 lg:grid-cols-3 lg:px-8">{tiles}</div>
    </section>
'''


def intro(it):
    bullets = "".join(f'<li class="flex items-start gap-3"><span class="mt-0.5 flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-gold text-white">{icon("check", "h-3.5 w-3.5")}</span><span>{e(b)}</span></li>' for b in it["bullets"])
    paras = "".join(f'<p class="mt-5 text-lg text-ink/75">{e(x)}</p>' for x in it["paras"])
    stats = "".join(f'<div class="rounded-2xl bg-white p-4 text-center {CARD}"><p class="font-display text-3xl font-semibold text-ocean">{e(v)}</p><p class="mt-1 text-xs font-semibold uppercase tracking-[0.14em] text-ink/55">{e(k)}</p></div>' for v, k in it["stats"])
    return f'''    <section class="py-20 lg:py-28" aria-labelledby="intro-title">
      <div class="mx-auto grid max-w-7xl items-center gap-12 px-5 lg:grid-cols-2 lg:gap-16 lg:px-8">
        <div class="reveal">
          {eyebrow(it["eyebrow"])}
          <h2 id="intro-title" class="mt-4 font-display text-4xl font-semibold sm:text-5xl">{e(it["title"])}</h2>
          {paras}
          <ul class="mt-7 space-y-3 text-ink/80">{bullets}</ul>
        </div>
        <div class="reveal relative">
          <div class="img-wrap overflow-hidden rounded-3xl shadow-2xl"><img src="{it["img"]}" alt="{e(it["alt"])}" class="h-[420px] w-full object-cover {it.get("pos", "")} lg:h-[520px]" loading="lazy" /></div>
          <div class="absolute -bottom-6 left-6 right-6 grid grid-cols-3 gap-3">{stats}</div>
        </div>
      </div>
    </section>
'''


def offer_card(c):
    feat = c.get("featured")
    base = "bg-ink text-white shadow-2xl ring-2 ring-gold lg:-mt-4 lg:mb-4" if feat else f"bg-white {CARD} hover:shadow-2xl"
    muted = "text-white/60" if feat else "text-ink/60"
    body = "text-white/80" if feat else "text-ink/75"
    li = "text-white/85" if feat else "text-ink/80"
    ring = "ring-ink" if feat else "ring-white"
    price_cls = "text-gold" if feat else ""
    btn = ("bg-gold hover:bg-gold-dark" if feat else "bg-ink hover:bg-ocean")
    pop = f'<span class="absolute right-4 top-4 z-10 rounded-full bg-gold px-3 py-1 text-xs font-bold text-white">{e(c["popular"])}</span>' if c.get("popular") else ""
    chip = (f'<span class="mt-6 rounded-full bg-ocean-light px-3 py-1 text-xs font-semibold text-ocean ring-1 ring-ocean/15">{e(c["chip"])}</span>' if c.get("chip") else "")
    bullets = "".join(f'<li class="flex gap-2"><span class="text-gold">✓</span> {e(b)}</li>' for b in c["bullets"])
    return f'''          <article class="reveal group relative flex flex-col overflow-hidden rounded-2xl transition hover:-translate-y-1 {base}">
            {pop}
            <div class="img-wrap relative h-52 overflow-hidden">
              <img src="{c["img"]}" alt="{e(c["alt"])}" class="h-full w-full object-cover {c.get("pos", "")} transition duration-700 group-hover:scale-105" loading="lazy" />
              <span class="absolute left-4 top-4 rounded-full bg-white/90 px-3 py-1 text-xs font-semibold text-ocean">{e(c["tag"])}</span>
            </div>
            <div class="flex flex-1 flex-col p-8">
              <div class="relative z-10 -mt-14 mb-5 flex flex-wrap items-center gap-3">
                <span class="flex h-12 w-12 shrink-0 items-center justify-center rounded-full bg-ocean text-white shadow-lg ring-4 {ring} transition group-hover:bg-gold">{icon(c["icon"])}</span>{chip}
              </div>
              <h3 class="font-display text-2xl font-semibold">{e(c["title"])}</h3>
              <p class="mt-1 text-sm {muted}">{e(c["meta"])}</p>
              <p class="mt-4 {body}">{e(c["desc"])}</p>
              <ul class="mt-6 space-y-2 text-sm {li}">{bullets}</ul>
              <div class="mt-auto flex items-end justify-between gap-4 pt-8">
                <p><span class="text-sm {muted}">{e(c["price_label"])}</span><br /><span class="font-display text-4xl font-semibold {price_cls}">{e(c["price"])}</span></p>
                <a href="#book" data-service="{html.escape(c["service"])}" aria-label="{html.escape(c.get("cta", "Book now"))}: {html.escape(c["title"])}" class="book-btn rounded-lg px-6 py-3 text-sm font-semibold text-white transition {btn}">{e(c.get("cta", "Book now"))}</a>
              </div>
            </div>
          </article>
'''


def offers(sec, sid="offers"):
    cols = sec.get("cols", "lg:grid-cols-3")
    cards = "".join(offer_card(c) for c in sec["cards"])
    return f'''    <section id="{sid}" class="bg-ocean-light/60 py-20 lg:py-28" aria-labelledby="{sid}-title">
      <div class="mx-auto max-w-7xl px-5 lg:px-8">
        {section_head(sec["eyebrow"], sec["title"], sec.get("lead"), hid=sid + "-title")}
        <div class="mt-16 grid gap-8 md:grid-cols-2 {cols}">
{cards}        </div>
      </div>
    </section>
'''


def price_table(t):
    heads = "".join(f'<th scope="col" class="whitespace-nowrap px-6 py-4 font-bold sm:px-8">{e(h)}</th>' for h in t["headers"])
    rows = []
    hl = t.get("highlight")
    for ri, row in enumerate(t["rows"]):
        cells = []
        for ci, v in enumerate(row[1:], start=1):
            if hl == (ri, ci):
                cells.append(f'<td class="px-6 py-3 sm:px-8"><span class="inline-block rounded-full bg-gold px-3 py-0.5 font-bold text-white shadow-sm">{e(v)}</span></td>')
            else:
                cells.append(f'<td class="px-6 py-3 font-medium sm:px-8">{e(v)}</td>')
        zebra = "bg-gold/[0.04]" if ri % 2 else "bg-white"
        rows.append(f'<tr class="{zebra} transition hover:bg-gold/10"><th scope="row" class="whitespace-nowrap px-6 py-3.5 font-semibold text-ink sm:px-8">{e(row[0])}</th>{"".join(cells)}</tr>')
    note = f'<p class="border-t border-gold/15 bg-gold/[0.03] px-6 py-4 text-xs text-ink/65 sm:px-8">{e(t["note"])}</p>' if t.get("note") else ""
    minw = t.get("minw", "min-w-[540px]")
    return f'''        <div class="reveal overflow-x-auto rounded-2xl border-t-4 border-gold bg-white {CARD}">
          <table class="w-full {minw} text-left text-sm">
            <caption class="px-6 pb-4 pt-7 text-left font-display text-2xl font-semibold text-ink sm:px-8"><span class="mr-2.5 inline-block h-2.5 w-2.5 rounded-full bg-gold align-middle" aria-hidden="true"></span>{e(t["caption"])}</caption>
            <thead><tr class="border-y border-gold/25 bg-ink text-xs uppercase tracking-[0.16em] text-gold">{heads}</tr></thead>
            <tbody class="divide-y divide-ink/10 text-ink/85">{"".join(rows)}</tbody>
          </table>
          {note}
        </div>
'''


def prices(sec, sid="prices", bg="bg-white"):
    tables = "".join(price_table(t) for t in sec["tables"])
    grid = "grid gap-8 lg:grid-cols-2" if sec.get("two_cols") else "space-y-8"
    return f'''    <section id="{sid}" class="{bg} py-20 lg:py-28" aria-labelledby="{sid}-title">
      <div class="mx-auto max-w-7xl px-5 lg:px-8">
        {section_head(sec["eyebrow"], sec["title"], sec.get("lead"), hid=sid + "-title")}
        <div class="mt-14 {grid}">
{tables}        </div>
        {sec.get("after", "")}
      </div>
    </section>
'''


def _calc_step(num, title, sub=""):
    sub_html = f'<p class="mt-0.5 text-sm text-ink/55">{e(sub)}</p>' if sub else ""
    return (f'<div class="flex items-start gap-3"><span class="flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-gold font-display text-lg font-bold text-white">{num}</span>'
            f'<div><h3 class="font-display text-2xl font-semibold text-ink">{e(title)}</h3>{sub_html}</div></div>')


def _stepper(name, value, lo, hi, label):
    btn = "flex h-10 w-10 items-center justify-center rounded-lg bg-ink/5 text-xl font-bold text-ink transition hover:bg-gold hover:text-white disabled:opacity-30 disabled:hover:bg-ink/5 disabled:hover:text-ink"
    return (f'<div class="calc-stepper flex items-center gap-2" data-min="{lo}" data-max="{hi}">'
            f'<button type="button" class="calc-dec {btn}" aria-label="Decrease {html.escape(label)}">−</button>'
            f'<input type="number" name="{name}" value="{value}" min="{lo}" max="{hi}" readonly aria-label="{html.escape(label)}" class="calc-qty w-12 bg-transparent text-center font-display text-2xl font-semibold text-ink outline-none [appearance:textfield] [&::-webkit-inner-spin-button]:appearance-none" />'
            f'<button type="button" class="calc-inc {btn}" aria-label="Increase {html.escape(label)}">+</button></div>')


def package_calculator(sec):
    """Interactive price builder: guests + lesson format + stay duration + accommodation + extras -> live total & WhatsApp quote."""
    card = f"rounded-2xl bg-white p-6 sm:p-8 {CARD}"
    tile = "block h-full cursor-pointer rounded-xl border-2 border-ink/10 bg-white p-4 transition hover:border-gold/60 peer-checked:border-gold peer-checked:bg-gold/[0.06] peer-checked:shadow-lg peer-checked:shadow-gold/10 peer-focus-visible:ring-2 peer-focus-visible:ring-gold/40 peer-disabled:cursor-not-allowed peer-disabled:opacity-45 peer-disabled:hover:border-ink/10"
    night_rate = sec["night_rate"]

    formats_html = []
    for i, f in enumerate(sec["formats"]):
        tag = f'€{f["session_price"]} / session'
        min_note = f' · {f["min_guests"]}+ guests' if f.get("min_guests", 1) > 1 else ""
        formats_html.append(f'''<label class="relative">
              <input type="radio" name="calc-format" class="calc-format peer sr-only" value="{i}" data-sprice="{f["session_price"]}" data-min="{f.get("min_guests", 1)}" data-label="{html.escape(f["label"])}"{" checked" if i == 0 else ""} />
              <span class="{tile}">
                <span class="flex items-center justify-between gap-2"><span class="font-semibold text-ink">{e(f["label"])}</span><span class="rounded-full bg-ocean-light px-2 py-0.5 text-xs font-bold text-ocean">{e(tag)}</span></span>
                <span class="mt-1 block text-xs text-ink/55">{e(f["desc"])}{e(min_note)}</span>
              </span>
            </label>''')

    packs_html = []
    default_sp = sec["formats"][0]["session_price"]
    for i, k in enumerate(sec["packages"]):
        pop = '<span class="absolute -top-2.5 right-3 rounded-full bg-gold px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider text-white">Popular</span>' if k.get("popular") else ""
        init_price = k["nights"] * night_rate + k["sessions"] * default_sp
        packs_html.append(f'''<label class="relative">
              <input type="radio" name="calc-pack" class="calc-pack peer sr-only" value="{i}" data-nights="{k["nights"]}" data-sessions="{k["sessions"]}" data-hours="{k["hours"]}" data-label="{html.escape(k["label"])}"{" checked" if k.get("popular") else ""} />
              <span class="{tile}">{pop}
                <span class="block font-display text-3xl font-semibold text-ink">{k["nights"]}<span class="ml-1 text-base font-medium text-ink/55">nights</span></span>
                <span class="mt-1 block text-sm font-semibold text-ocean">{k["sessions"]} sessions ({k["hours"]}h)</span>
                <span class="calc-pack-price mt-3 block font-display text-2xl font-semibold text-gold">€{init_price}</span>
                <span class="block text-xs text-ink/50">per guest</span>
              </span>
            </label>''')

    rooms_html = []
    for i, r in enumerate(sec["rooms"]):
        min_note = f' · {r["min_guests"]}+ guests' if r.get("min_guests", 1) > 1 else ""
        rooms_html.append(f'''<label class="relative">
              <input type="radio" name="calc-room" class="calc-room peer sr-only" value="{i}" data-min="{r.get("min_guests", 1)}" data-label="{html.escape(r["label"])}"{" checked" if i == 0 else ""} />
              <span class="{tile}">
                <span class="flex items-center justify-between gap-2"><span class="font-semibold text-ink">{e(r["label"])}</span><span class="rounded-full bg-ocean-light px-2 py-0.5 text-xs font-bold text-ocean">€{night_rate} / night</span></span>
                <span class="mt-1 block text-xs text-ink/55">{e(r["desc"])}{e(min_note)}</span>
              </span>
            </label>''')

    unit_txt = {"guest": "per guest", "guest_night": "per guest / night", "group": "per booking"}
    extras_html = []
    for x in sec["extras"]:
        price_tag = f'€{x["price"]} <span class="font-normal text-ink/50">{unit_txt[x["unit"]]}</span>'
        data = f'data-price="{x["price"]}" data-unit="{x["unit"]}" data-label="{html.escape(x["label"])}"'
        head_html = (f'<span class="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-ocean-light text-ocean">{icon(x["icon"])}</span>'
                     f'<span class="min-w-0 flex-1"><span class="block font-semibold text-ink">{e(x["label"])}</span>'
                     f'<span class="block text-xs text-ink/55">{e(x["desc"])}</span>'
                     f'<span class="mt-1 block text-sm font-bold text-gold">{price_tag}</span></span>')
        if x.get("max"):
            extras_html.append(f'''<div class="calc-extra flex flex-wrap items-center gap-4 rounded-xl border-2 border-ink/10 p-4 sm:flex-nowrap" {data} data-kind="qty">
              {head_html}
              {_stepper("x-" + x["id"], 0, 0, x["max"], x["label"])}
            </div>''')
        else:
            extras_html.append(f'''<label class="relative block">
              <input type="checkbox" class="calc-extra peer sr-only" {data} data-kind="check" />
              <span class="flex cursor-pointer items-center gap-4 rounded-xl border-2 border-ink/10 p-4 transition hover:border-gold/60 peer-checked:border-gold peer-checked:bg-gold/[0.06] peer-focus-visible:ring-2 peer-focus-visible:ring-gold/40">
                {head_html}
                <span class="flex h-7 w-7 shrink-0 items-center justify-center rounded-md border-2 border-ink/20 text-transparent transition [.peer:checked~span_&]:border-gold [.peer:checked~span_&]:bg-gold [.peer:checked~span_&]:text-white">{icon("check", "h-4 w-4")}</span>
              </span>
            </label>''')

    return f'''    <section id="prices" class="bg-white py-20 lg:py-28" aria-labelledby="prices-title">
      <div class="mx-auto max-w-7xl px-5 lg:px-8">
        {section_head(sec["eyebrow"], sec["title"], sec.get("lead"), hid="prices-title")}
        <div id="pack-calc" data-night-rate="{night_rate}" class="mt-14 grid gap-8 lg:grid-cols-[1fr_380px] lg:items-start">
          <div class="space-y-6">
            <div class="reveal border-t-4 border-gold {card}">
              {_calc_step(1, "Guests & lesson format", "Group lessons (€60/session) for 2+ guests · Semi-private (€90) & Private (€110) for solo or groups.")}
              <div class="mt-6 flex flex-wrap items-center justify-between gap-4 rounded-xl bg-ocean-light/50 p-4">
                <span class="flex items-center gap-3"><span class="flex h-11 w-11 items-center justify-center rounded-xl bg-white text-ocean">{icon("users")}</span><span><span class="block font-semibold text-ink">Number of guests</span><span id="calc-guest-hint" class="block text-xs text-ink/55">2+ guests unlocks Group (€60/session) &amp; Private Apartment</span></span></span>
                {_stepper("calc-guests", 2, 1, 12, "number of guests")}
              </div>
              <div class="mt-4 grid gap-3 sm:grid-cols-3">{"".join(formats_html)}</div>
            </div>
            <div class="reveal {card}">
              {_calc_step(2, "Choose your stay", f"Riad accommodation (€{night_rate}/night/guest) + 2h wing foil sessions & 2027 gear included.")}
              <div class="mt-6 grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-5">{"".join(packs_html)}</div>
            </div>
            <div class="reveal {card}">
              {_calc_step(3, "Accommodation style", f"€{night_rate} per night per guest · breakfast included.")}
              <div class="mt-6 grid gap-3 sm:grid-cols-2">{"".join(rooms_html)}</div>
            </div>
            <div class="reveal {card}">
              {_calc_step(4, "Add extras", "Optional — pick what makes your trip perfect.")}
              <div class="mt-6 grid gap-3 md:grid-cols-2">{"".join(extras_html)}</div>
            </div>
          </div>

          <aside class="reveal lg:sticky lg:top-28" aria-live="polite">
            <div class="overflow-hidden rounded-2xl bg-ink text-white shadow-2xl shadow-ink/30 ring-2 ring-gold">
              <div class="border-b border-white/10 p-6">
                {eyebrow("Your quote")}
                <p id="calc-title" class="mt-2 font-display text-2xl font-semibold"></p>
                <p id="calc-sub" class="text-sm text-white/60"></p>
              </div>
              <ul id="calc-lines" class="space-y-3 p-6 text-sm"></ul>
              <div class="border-t border-white/10 bg-white/[0.03] p-6">
                <div class="flex items-end justify-between gap-4">
                  <span class="text-sm text-white/65">Estimated total</span>
                  <span id="calc-total" class="font-display text-5xl font-semibold text-gold">€0</span>
                </div>
                <p id="calc-pp" class="mt-1 text-right text-sm text-white/60"></p>
                <button type="button" id="calc-wa" class="mt-6 flex w-full items-center justify-center gap-2 rounded-lg bg-gold px-6 py-4 font-bold text-white shadow-lg shadow-gold/30 transition hover:bg-gold-dark">Send this quote on WhatsApp</button>
                <a href="#book" id="calc-book" class="mt-3 block rounded-lg border border-white/20 py-3 text-center text-sm font-semibold text-white/85 transition hover:border-gold hover:text-gold">Or use the booking form</a>
                <p class="mt-4 text-xs leading-relaxed text-white/45">{e(sec["note"])}</p>
              </div>
            </div>
          </aside>
        </div>
      </div>
    </section>
'''


def packs(sec, sid="packs"):
    cards = []
    for k in sec["items"]:
        pop = k.get("popular")
        cls = "bg-ink text-white ring-2 ring-gold shadow-2xl" if pop else f"bg-white {CARD}"
        mut = "text-white/65" if pop else "text-ink/60"
        badge = '<span class="absolute right-4 top-4 rounded-full bg-gold px-3 py-1 text-xs font-bold text-white">Most popular</span>' if pop else ""
        feats = "".join(f'<li class="flex gap-2"><span class="text-gold">✓</span> {e(f)}</li>' for f in k["features"])
        cards.append(f'''          <article class="reveal group relative flex flex-col rounded-2xl p-7 transition hover:-translate-y-1 {cls}">
            {badge}
            <span class="flex h-12 w-12 items-center justify-center rounded-xl {"bg-gold" if pop else "bg-ocean-light text-ocean group-hover:bg-gold group-hover:text-white"} transition">{icon(k.get("icon", "home"), "h-6 w-6")}</span>
            <h3 class="mt-5 font-display text-2xl font-semibold">{e(k["title"])}</h3>
            <p class="mt-1 text-sm {mut}">{e(k["meta"])}</p>
            <ul class="mt-5 space-y-2 text-sm">{feats}</ul>
            <div class="mt-auto pt-7">
              <p class="text-sm {mut}">{e(k.get("price_label", "per person"))}</p>
              <p class="font-display text-4xl font-semibold {"text-gold" if pop else ""}">{e(k["price"])}</p>
              <a href="#book" data-service="{html.escape(k["service"])}" aria-label="Book: {html.escape(k["service"])}" class="book-btn mt-5 block rounded-lg py-3 text-center text-sm font-semibold transition {"bg-gold text-white hover:bg-gold-dark" if pop else "bg-ink text-white hover:bg-ocean"}">Book this package</a>
            </div>
          </article>
''')
    cols = sec.get("cols", "lg:grid-cols-3")
    bg = sec.get("bg", "bg-ocean-light/60")
    qnav = ""
    if sec.get("quick_nav"):
        qlinks = "".join(
            f'<a href="#{qid}" class="group flex items-center justify-between gap-4 rounded-2xl border-t-4 border-gold bg-white px-6 py-5 shadow-md ring-1 ring-ink/8 transition hover:-translate-y-1 hover:shadow-xl hover:ring-gold/40">'
            f'<div><span class="block text-[11px] font-extrabold uppercase tracking-[0.16em] text-gold">{e(qtag)}</span>'
            f'<span class="mt-1 block font-display text-2xl font-bold text-ink transition group-hover:text-ocean">{e(qtitle)}</span></div>'
            f'<span class="shrink-0 rounded-full bg-ink px-3.5 py-1.5 text-xs font-bold text-white transition group-hover:bg-gold">{e(qsub)}</span></a>'
            for qid, qtag, qtitle, qsub in sec["quick_nav"]
        )
        qnav = f'<nav aria-label="Jump to package format" class="reveal mb-14 grid gap-4 sm:grid-cols-3">{qlinks}</nav>\n        '
    if sec.get("banner"):
        b = sec["banner"]
        chips = "".join(
            f'<div class="flex items-center gap-2.5 rounded-xl bg-white px-4 py-2.5 shadow-sm ring-1 ring-ink/8">'
            f'<span class="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-gold/10 text-gold">{icon(ci, "h-4 w-4")}</span>'
            f'<div><span class="block text-[10px] font-bold uppercase tracking-[0.14em] text-ink/45">{e(cl)}</span>'
            f'<span class="block text-sm font-bold text-ink">{e(cv)}</span></div></div>'
            for ci, cl, cv in b["chips"]
        )
        head_block = (
            f'<div class="reveal">'
            f'<div class="flex flex-col gap-6 lg:flex-row lg:items-end lg:justify-between">'
            f'<div class="flex items-start gap-5">'
            f'<span class="select-none font-display text-7xl font-extrabold leading-none tracking-tighter text-gold/20 sm:text-8xl" aria-hidden="true">{e(b["num"])}</span>'
            f'<div>'
            f'<span class="inline-flex items-center gap-2 rounded-full bg-gold/10 px-3.5 py-1 text-xs font-extrabold uppercase tracking-[0.16em] text-gold">'
            f'<span class="h-1.5 w-1.5 rounded-full bg-gold" aria-hidden="true"></span>{e(b["step"])}</span>'
            f'<h2 id="{sid}-title" class="mt-2.5 font-display text-4xl font-bold tracking-tight text-ink sm:text-5xl">{b["title_html"]}</h2>'
            f'<p class="mt-2 max-w-xl text-base text-ink/65">{e(sec["lead"])}</p>'
            f'</div></div>'
            f'<div class="flex flex-wrap gap-2.5 lg:justify-end">{chips}</div>'
            f'</div>'
            f'<div class="mt-7 h-px w-full bg-gradient-to-r from-gold via-gold/30 to-transparent" aria-hidden="true"></div>'
            f'</div>'
        )
    else:
        head_block = section_head(sec["eyebrow"], sec["title"], sec.get("lead"), hid=sid + "-title")
    return f'''    <section id="{sid}" class="{bg} py-20 lg:py-28" aria-labelledby="{sid}-title">
      <div class="mx-auto max-w-7xl px-5 lg:px-8">
        {qnav}{head_block}
        <div class="mt-14 grid gap-6 sm:grid-cols-2 {cols}">
{"".join(cards)}        </div>
        {f'<p class="reveal mt-8 text-center text-sm text-ink/60">{e(sec["note"])}</p>' if sec.get("note") else ""}
      </div>
    </section>
'''


def included(sec):
    inc = "".join(f'<li class="flex items-start gap-3"><span class="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-ocean-light text-ocean">{icon(i)}</span><span><strong class="text-ink">{e(t)}:</strong> {e(d)}</span></li>' for i, t, d in sec["included"])
    con = "".join(f'<li class="flex items-start gap-3"><span class="mt-1.5 h-2 w-2 shrink-0 rounded-full bg-gold"></span><span><strong class="text-ink">{e(t)}:</strong> {e(d)}</span></li>' for t, d in sec["conditions"])
    return f'''    <section class="bg-ocean-light/60 py-20 lg:py-28" aria-label="What's included and conditions">
      <div class="mx-auto grid max-w-7xl gap-8 px-5 lg:grid-cols-2 lg:px-8">
        <div class="reveal rounded-2xl bg-white p-8 {CARD} sm:p-10">
          {eyebrow("What's Included")}
          <h2 class="mt-2 font-display text-3xl font-semibold">{e(sec["inc_title"])}</h2>
          <ul class="mt-7 space-y-4 text-sm text-ink/75">{inc}</ul>
        </div>
        <div class="reveal rounded-2xl bg-white p-8 {CARD} sm:p-10">
          {eyebrow("Conditions & Good to Know", "text-ocean")}
          <h2 class="mt-2 font-display text-3xl font-semibold">{e(sec["con_title"])}</h2>
          <ul class="mt-7 space-y-4 text-sm text-ink/75">{con}</ul>
        </div>
      </div>
    </section>
'''


def levels(sec):
    steps = []
    for n, (title, dur, text, skills) in enumerate(sec["steps"], start=1):
        sk = "".join(f'<span class="rounded-full bg-white/10 px-2.5 py-1 text-[11px] font-semibold text-white/85">{e(s)}</span>' for s in skills)
        steps.append(f'''          <li class="reveal group relative flex flex-col rounded-2xl p-7 glass transition hover:-translate-y-1 hover:border-gold/60">
            <div class="flex items-center justify-between"><span class="font-display text-5xl font-bold text-white/15 transition group-hover:text-gold">{n:02d}</span><span class="rounded-full bg-gold px-3 py-1 text-xs font-bold text-white">{e(dur)}</span></div>
            <h3 class="mt-4 font-display text-2xl font-semibold">{e(title)}</h3>
            <p class="mt-3 text-sm text-white/75">{e(text)}</p>
            <div class="mt-5 flex flex-wrap gap-2">{sk}</div>
          </li>
''')
    cols = sec.get("cols", "lg:grid-cols-4")
    return f'''    <section id="levels" class="relative overflow-hidden bg-ink py-20 text-white lg:py-28" aria-labelledby="levels-title">
      <div class="pointer-events-none absolute -right-40 -top-40 h-[500px] w-[500px] rounded-full bg-ocean/30 blur-3xl" aria-hidden="true"></div>
      <div class="relative mx-auto max-w-7xl px-5 lg:px-8">
        {section_head(sec["eyebrow"], sec["title"], sec.get("lead"), dark=True, hid="levels-title")}
        <ol class="mt-14 grid gap-6 sm:grid-cols-2 {cols}">
{"".join(steps)}        </ol>
        {f'<p class="reveal mt-10 text-center text-sm text-white/60">{e(sec["note"])}</p>' if sec.get("note") else ""}
      </div>
    </section>
'''


def certs(sec):
    cards = []
    for src, name, full, text in sec["items"]:
        if src and src.startswith("icon:"):
            logo = f'<span class="flex items-center gap-3 text-white">{icon(src[5:], "h-9 w-9")}<span class="font-display text-2xl font-bold tracking-[0.12em]">{e(name)}</span></span>'
        elif src:
            logo = f'<img src="{src}" alt="{e(name)}" class="h-9 w-auto max-w-[150px] object-contain" loading="lazy" />'
        else:
            logo = f'<span class="font-display text-3xl font-bold tracking-[0.12em] text-white">{e(name)}</span>'
        cards.append(f'''          <article class="reveal group flex flex-col rounded-2xl bg-white p-7 {CARD} transition hover:-translate-y-1 hover:ring-2 hover:ring-gold">
            <div class="flex h-20 items-center justify-center rounded-xl bg-ocean px-5 transition group-hover:bg-gold">{logo}</div>
            <h3 class="mt-5 font-display text-xl font-semibold transition group-hover:text-gold">{e(full)}</h3>
            <p class="mt-2 text-sm text-ink/70">{e(text)}</p>
          </article>
''')
    cols = sec.get("cols", "lg:grid-cols-3")
    return f'''    <section id="certifications" class="bg-white py-20 lg:py-28" aria-labelledby="certs-title">
      <div class="mx-auto max-w-7xl px-5 lg:px-8">
        {section_head(sec["eyebrow"], sec["title"], sec.get("lead"), hid="certs-title")}
        <div class="mt-14 grid gap-6 sm:grid-cols-2 {cols}">
{"".join(cards)}        </div>
        <div class="reveal mt-10 flex flex-col items-center gap-5 rounded-2xl bg-ocean-light/60 p-6 text-center lg:flex-row lg:text-left">
          <img src="assets/logos/ministere-tourisme-maroc.png" alt="Ministère du Tourisme du Maroc" class="h-14 w-auto shrink-0 object-contain" loading="lazy" />
          <p class="flex-1 text-sm text-ink/75 lg:border-l lg:border-ink/10 lg:pl-6"><strong class="text-ink">Official Moroccan tourism standards.</strong> Insured beachfront school on Essaouira Main Beach with certified instructors, beach quad support and walkie-talkie radio helmets.</p>
          <a href="#book" class="shrink-0 rounded-lg bg-gold px-6 py-3 text-sm font-bold text-white transition hover:bg-gold-dark">Book with confidence</a>
        </div>
      </div>
    </section>
'''


def gallery(sec):
    items = []
    for i, (src, alt) in enumerate(sec["photos"]):
        items.append(f'''          <figure class="break-inside-avoid">
            <button type="button" class="gallery-item group relative block w-full overflow-hidden rounded-2xl bg-ocean-light shadow-[0_10px_30px_rgba(3,26,43,0.08)] ring-1 ring-ink/5 transition duration-300 hover:-translate-y-0.5 hover:ring-2 hover:ring-gold focus:outline-none focus:ring-2 focus:ring-gold" aria-label="Open photo {i + 1}">
              <img src="{src}" alt="{e(alt)}" loading="lazy" class="h-auto w-full object-cover transition duration-700 group-hover:scale-105" />
              <span class="pointer-events-none absolute inset-0 bg-gradient-to-t from-ink/55 via-transparent to-transparent opacity-0 transition duration-300 group-hover:opacity-100"></span>
              <span class="pointer-events-none absolute bottom-3 right-3 flex h-9 w-9 items-center justify-center rounded-full bg-white/95 text-ocean opacity-0 shadow-md transition duration-300 group-hover:bg-gold group-hover:text-white group-hover:opacity-100" aria-hidden="true"><svg class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></svg></span>
            </button>
          </figure>
''')
    credit = f'<p class="mt-6 text-center text-xs text-ink/45">{sec["credit"]}</p>' if sec.get("credit") else ""
    return f'''    <section id="gallery" class="bg-white py-20 lg:py-28" aria-labelledby="gallery-title">
      <div class="mx-auto max-w-7xl px-5 lg:px-8">
        <div class="reveal flex flex-col gap-5 sm:flex-row sm:items-end sm:justify-between">
          <div class="max-w-2xl">{eyebrow(sec["eyebrow"])}<h2 id="gallery-title" class="mt-3 font-display text-4xl font-semibold sm:text-5xl">{e(sec["title"])}</h2><p class="mt-4 text-lg text-ink/70">Tap any photo to view it full screen.</p></div>
          <a href="#book" class="inline-flex items-center gap-2 self-start rounded-lg bg-ocean px-6 py-3 text-sm font-semibold text-white transition hover:bg-gold sm:self-auto">Book your session →</a>
        </div>
        <div class="reveal mt-12 columns-2 gap-4 space-y-4 md:columns-3 {sec.get("lg_cols", "lg:columns-4")}">
{"".join(items)}        </div>
        {credit}
      </div>
      <div id="gallery-lightbox" class="fixed inset-0 z-[60] hidden items-center justify-center bg-ink/95 p-4 backdrop-blur-sm" role="dialog" aria-modal="true" aria-label="Photo viewer">
        <button type="button" id="lb-close" class="absolute right-4 top-4 flex h-11 w-11 items-center justify-center rounded-full bg-white/10 text-white transition hover:bg-gold" aria-label="Close photo viewer">✕</button>
        <button type="button" id="lb-prev" class="absolute left-3 top-1/2 flex h-11 w-11 -translate-y-1/2 items-center justify-center rounded-full bg-white/10 text-2xl text-white transition hover:bg-gold sm:left-6" aria-label="Previous photo">‹</button>
        <figure class="flex max-h-[88vh] max-w-5xl flex-col items-center">
          <img id="lb-img" alt="" class="max-h-[80vh] w-auto rounded-2xl object-contain shadow-2xl" />
          <figcaption class="mt-4 flex items-center gap-3 text-xs font-semibold uppercase tracking-[0.16em] text-white/75"><span id="lb-count" class="rounded-full bg-gold px-2.5 py-0.5 text-white"></span><span id="lb-caption"></span></figcaption>
        </figure>
        <button type="button" id="lb-next" class="absolute right-3 top-1/2 flex h-11 w-11 -translate-y-1/2 items-center justify-center rounded-full bg-white/10 text-2xl text-white transition hover:bg-gold sm:right-6" aria-label="Next photo">›</button>
      </div>
    </section>
'''


PLATFORMS = [("assets/logos/tripadvisor.svg", "Tripadvisor", "h-6"), ("assets/logos/getyourguide-full.svg", "GetYourGuide", "h-7"),
             ("assets/logos/civitatis-wordmark.png", "Civitatis", "h-5"), ("assets/logos/viator-full.png", "Viator", "h-5"),
             ("assets/logos/booksurfcamps.svg", "BookSurfCamps", "h-6")]


def reviews(sec):
    def plat_li(s, a, h, hidden=False):
        aria = ' aria-hidden="true"' if hidden else ""
        return (f'<li class="mr-5 flex w-[240px] shrink-0 flex-col items-center rounded-2xl bg-white px-6 py-5 shadow-[0_10px_30px_rgba(3,26,43,0.07)] ring-1 ring-ink/5 transition hover:-translate-y-1 hover:shadow-[0_18px_40px_rgba(3,26,43,0.12)]"{aria}>'
                f'<div class="flex h-10 w-full items-center justify-center"><img src="{s}" alt="{"" if hidden else a}" class="{h} max-w-[160px] w-auto object-contain" loading="lazy" /></div>'
                f'<div class="mt-4 flex w-full items-center justify-between border-t border-ink/5 pt-3"><span class="text-sm tracking-[0.12em] text-gold" aria-label="5 out of 5 stars">★★★★★</span>'
                f'<span class="font-display text-base font-bold text-ink">5.0 <span class="text-xs font-medium text-ink/45">/ 5</span></span></div></li>')

    def review_li(item, hidden=False):
        quote, name, origin, avatar, pos, plat = item
        pl = next((x for x in PLATFORMS if x[1] == plat), PLATFORMS[0])
        aria = ' aria-hidden="true"' if hidden else ""
        if avatar:
            face = f'<img src="{avatar}" alt="{"" if hidden else e(name)}" width="44" height="44" loading="lazy" class="h-11 w-11 shrink-0 rounded-full object-cover {pos} ring-4 ring-ocean-light" />'
        else:
            initials = "".join(w[0] for w in name.replace(".", "").split()[:2]).upper()
            face = f'<span class="flex h-11 w-11 shrink-0 items-center justify-center rounded-full bg-gradient-to-br {pos} font-display text-lg font-bold text-white ring-4 ring-ocean-light" aria-hidden="true">{initials}</span>'
        return (f'<li class="mr-5 w-[320px] shrink-0 sm:w-[380px]"{aria}><figure class="relative flex h-full flex-col justify-between overflow-hidden rounded-2xl bg-white p-7 shadow-[0_10px_30px_rgba(3,26,43,0.07)] ring-1 ring-ink/5 transition hover:shadow-[0_18px_40px_rgba(3,26,43,0.12)]">'
                f'<div><div class="flex items-center justify-between gap-4"><span class="text-sm tracking-[0.12em] text-gold" aria-label="5 out of 5 stars">★★★★★</span>'
                f'<img src="{pl[0]}" alt="{"" if hidden else "Review on " + pl[1]}" class="h-5 w-auto max-w-[120px] object-contain" loading="lazy" /></div>'
                f'<blockquote class="mt-5 text-[15px] leading-relaxed text-ink/80">“{e(quote)}”</blockquote></div>'
                f'<figcaption class="mt-6 flex items-center gap-3 border-t border-ink/5 pt-5">{face}'
                f'<span class="text-sm"><strong class="block text-ink">{e(name)}</strong><span class="text-ink/55">{e(origin)}</span></span></figcaption></figure></li>')

    items = list(sec["items"])
    if len(items) < 5:
        extra = [r for r in HOME_REVIEWS if r[1] not in {i[1] for i in items}]
        items += extra[: 5 - len(items)]
    plats = "".join(plat_li(*p) for p in PLATFORMS) + "".join(plat_li(*p, hidden=True) for p in PLATFORMS)
    cards = "".join(review_li(r) for r in items) + "".join(review_li(r, hidden=True) for r in items)
    return f'''    <section id="reviews" class="relative overflow-hidden bg-gradient-to-b from-ocean-light/70 via-white to-white py-20 lg:py-28" aria-labelledby="reviews-title">
      <div class="pointer-events-none absolute -left-32 top-0 h-[420px] w-[420px] rounded-full bg-ocean/10 blur-[110px]" aria-hidden="true"></div>
      <div class="pointer-events-none absolute -right-24 top-24 h-[360px] w-[360px] rounded-full bg-gold/10 blur-[110px]" aria-hidden="true"></div>
      <div class="relative mx-auto max-w-7xl px-5 lg:px-8">
        <div class="reveal grid items-center gap-10 lg:grid-cols-[auto_1fr] lg:gap-16">
          <div class="flex items-center gap-6 rounded-2xl bg-white px-7 py-6 {CARD}">
            <p class="bg-gradient-to-br from-ocean to-ink bg-clip-text font-display text-[5rem] font-bold leading-none text-transparent sm:text-[6rem]">5.0</p>
            <div class="border-l border-ink/10 pl-6"><p class="text-xl tracking-[0.18em] text-gold" aria-label="5 out of 5 stars">★★★★★</p><p class="mt-2 text-xs font-extrabold uppercase tracking-[0.2em] text-ocean">Rated 5.0 / 5</p><p class="mt-1 text-xs text-ink/55">Across 5 booking platforms</p></div>
          </div>
          <div>{eyebrow(sec["eyebrow"])}<h2 id="reviews-title" class="mt-3 font-display text-4xl font-semibold sm:text-5xl">{e(sec["title"])}</h2><p class="mt-4 max-w-xl text-lg text-ink/65">{e(sec["lead"])}</p></div>
        </div>
      </div>
      <div class="marquee relative mt-14" aria-label="Rated 5.0 on Tripadvisor, GetYourGuide, Civitatis, Viator and BookSurfCamps">
        <ul class="marquee-track py-4">{plats}</ul>
      </div>
      <div class="marquee marquee-reverse relative mt-6">
        <ul class="marquee-track marquee-slow items-stretch py-4">{cards}</ul>
      </div>
    </section>
'''


HOME_REVIEWS = [
    ("Zero prior foil experience and I was flying on my third session. The radio helmet feedback made a massive difference.",
     "Claire M.", "Lyon, France · Discovery Course", "assets/reviews/claire.jpg", "object-center", "Tripadvisor"),
    ("Swapping from a 5 m² in the morning to a 3.5 m² when the afternoon Alizés kicked in — right on Main Beach — unbeatable.",
     "Thomas K.", "Zurich, Switzerland · Weekly Rental", "assets/reviews/thomas.jpg", "object-center", "GetYourGuide"),
    ("Two private sessions to unlock my foiling jibes, then a Sidi Kaouki downwinder with the team. Warmest welcome in Essaouira.",
     "Daniel R.", "London, UK · Private Coaching", "assets/reviews/daniel.jpg", "object-[50%_18%]", "BookSurfCamps"),
    ("Super patient instructors and brand-new Duotone gear. The whole progression felt safe and really well structured.",
     "Sofia L.", "Madrid, Spain · Progression Course", "assets/reviews/sarah.jpg", "object-center", "Civitatis"),
    ("Booked a 3-night package: lessons, wind briefings and great vibes. Already planning to come back next season.",
     "Jonas B.", "Berlin, Germany · Wing Foil Package", "assets/reviews/jonas.jpg", "object-top", "Viator"),
]


def faq(sec, items):
    blocks = []
    for n, (q, a) in enumerate(items, start=1):
        blocks.append(f'''          <div class="faq-item">
            <h3><button type="button" class="faq-btn flex w-full items-center justify-between gap-6 py-6 text-left text-lg font-semibold" aria-expanded="false" aria-controls="faq-{n}" id="faq-btn-{n}">{e(q)}<span class="faq-icon flex-none text-2xl text-gold transition-transform" aria-hidden="true">+</span></button></h3>
            <div class="faq-panel" id="faq-{n}" role="region" aria-labelledby="faq-btn-{n}"><div><p class="pb-6 text-ink/75">{e(a)}</p></div></div>
          </div>
''')
    pages = (len(items) + 4) // 5
    return f'''    <section id="faq" class="bg-white py-20 lg:py-28" aria-labelledby="faq-title">
      <div class="mx-auto max-w-3xl px-5 lg:px-8">
        <div class="reveal text-center">{eyebrow("FAQ")}<h2 id="faq-title" class="mt-4 font-display text-4xl font-semibold sm:text-5xl">{e(sec["title"])}</h2><p class="mt-4 text-ink/65">{len(items)} answers · 5 questions per slide</p></div>
        <div class="mt-12 divide-y divide-ink/10 border-y border-ink/10" id="faq-list">
{"".join(blocks)}        </div>
        <div class="mt-8 flex items-center justify-between gap-3 border-t border-ink/10 pt-6">
          <button type="button" id="faq-prev" class="inline-flex items-center gap-2 rounded-lg bg-gold px-5 py-2.5 text-sm font-semibold text-white shadow-sm transition hover:bg-gold-dark disabled:cursor-not-allowed disabled:opacity-40">← Previous</button>
          <div class="flex items-center gap-3"><span id="faq-page-label" class="whitespace-nowrap text-xs font-extrabold uppercase tracking-[0.16em] text-ocean">Slide 1 / {pages}</span><div id="faq-dots" class="hidden items-center gap-1 sm:flex" aria-hidden="true"></div></div>
          <button type="button" id="faq-next" class="inline-flex items-center gap-2 rounded-lg bg-gold px-5 py-2.5 text-sm font-semibold text-white shadow-sm transition hover:bg-gold-dark disabled:cursor-not-allowed disabled:opacity-40">Next →</button>
        </div>
      </div>
    </section>
'''


def booking(p):
    opts = "".join(f'<option value="{a}"{" selected" if a == p["activity"] else ""}>{a}</option>' for a in ACTIVITIES)
    people = "".join(f'<option value="{v}">{v}</option>' for v in ["1", "2", "3", "4", "5+"])
    inp = "mt-2 w-full rounded-lg border border-white/15 bg-white/5 px-4 py-3 text-white placeholder-white/40 outline-none transition focus:border-gold focus:ring-2 focus:ring-gold/30"
    return f'''    <section id="book" class="relative overflow-hidden bg-ink py-20 text-white lg:py-28" aria-labelledby="book-title">
      <img src="{p["book_img"]}" alt="" class="absolute inset-0 h-full w-full object-cover opacity-25" loading="lazy" aria-hidden="true" />
      <div class="absolute inset-0 bg-gradient-to-br from-ink via-ink/90 to-[#034358]/80" aria-hidden="true"></div>
      <div class="relative mx-auto grid max-w-7xl gap-12 px-5 lg:grid-cols-[1fr_1.1fr] lg:px-8">
        <div class="reveal">
          {eyebrow("Book on WhatsApp")}
          <h2 id="book-title" class="mt-4 font-display text-4xl font-semibold sm:text-5xl">{e(p["book_title"])}</h2>
          <p class="mt-5 text-lg text-white/80">Send your details and we reply on WhatsApp with availability, the best wind and tide window for your dates, and a confirmed time slot.</p>
          <ul class="mt-8 space-y-4">
            <li class="flex items-center gap-4"><span class="flex h-11 w-11 items-center justify-center rounded-xl bg-gold">{icon("clock")}</span><span><strong class="block">Fast reply</strong><span class="text-sm text-white/65">Open daily 09:00 – 19:00</span></span></li>
            <li class="flex items-center gap-4"><span class="flex h-11 w-11 items-center justify-center rounded-xl bg-gold">{icon("pin")}</span><span><strong class="block">Main Beach, Essaouira</strong><a href="{MAPS_URL}" target="_blank" rel="noopener" class="text-sm text-white/65 hover:text-gold">Open on Google Maps ↗</a></span></li>
            <li class="flex items-center gap-4"><span class="flex h-11 w-11 items-center justify-center rounded-xl bg-gold">{icon("globe")}</span><span><strong class="block">English · Français · العربية</strong><span class="text-sm text-white/65">Multilingual certified coaches</span></span></li>
          </ul>
          <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="js-wa-link mt-8 inline-flex items-center gap-2 rounded-lg bg-[#25D366] px-6 py-3.5 font-bold text-white transition hover:brightness-110">WhatsApp {WA_DISPLAY}</a>
        </div>
        <form id="booking-form" class="reveal rounded-2xl p-6 glass sm:p-8" novalidate>
          <div class="grid gap-5 sm:grid-cols-2">
            <label class="block sm:col-span-2"><span class="text-sm font-semibold">Full name *</span><input name="name" type="text" required autocomplete="name" placeholder="Your full name" class="{inp}" /><span data-err="name" class="mt-1 hidden text-xs text-red-300">Please enter your name.</span></label>
            <label class="block"><span class="text-sm font-semibold">Preferred date *</span><input name="date" type="date" required class="{inp} [color-scheme:dark]" /><span data-err="date" class="mt-1 hidden text-xs text-red-300">Please choose a date.</span></label>
            <label class="block"><span class="text-sm font-semibold">Number of people</span><select name="people" class="{inp} [&>option]:text-ink">{people}</select></label>
            <label class="block sm:col-span-2"><span class="text-sm font-semibold">Activity *</span><select id="f-service" name="service" class="{inp} [&>option]:text-ink">{opts}</select></label>
            <label class="block sm:col-span-2"><span class="text-sm font-semibold">Message</span><textarea name="message" rows="4" placeholder="Your level, preferred format, questions…" class="{inp}"></textarea></label>
            <input type="text" name="company" tabindex="-1" autocomplete="off" class="hidden" aria-hidden="true" />
          </div>
          <input type="hidden" name="detail" id="f-detail" value="" />
          <button type="submit" class="mt-6 w-full rounded-lg bg-gold px-6 py-4 font-bold text-white shadow-lg shadow-gold/30 transition hover:bg-gold-dark">Send booking request on WhatsApp</button>
          <p id="form-status" class="mt-4 hidden rounded-xl bg-emerald-500/15 px-4 py-3 text-center text-sm text-emerald-300"></p>
        </form>
      </div>
    </section>
'''


def related(current):
    cards = [
        ("wing-foil-lessons.html", "assets/lesson-semiprivate.jpg", "Wing Foil Lessons", "Group, semi-private & private 2-hour lessons from €60."),
        ("wing-foil-rental.html", "assets/rental-fullday.jpg", "Wing Foil Rental", "2027 Duotone & Eleveight gear from €25 per hour."),
        ("wing-foil-packages.html", "assets/gallery/wingfoil-05.jpg", "Wing Foil Packages", "Lessons + accommodation stays in Essaouira."),
        ("surf-essaouira.html", "assets/surf/surf-02.jpg", "Surf Lessons", "ISA surf coaching for all levels from €30."),
        ("kitesurf-essaouira.html", "assets/kite/kite-03.jpg", "Kitesurf Lessons", "IKO kitesurf courses from €55."),
    ]
    out = "".join(f'''<a href="{f}" class="reveal group overflow-hidden rounded-2xl bg-white {CARD} transition hover:-translate-y-1 hover:ring-2 hover:ring-gold">
            <div class="img-wrap h-36 overflow-hidden"><img src="{img}" alt="{e(t)} in Essaouira" class="h-full w-full object-cover transition duration-700 group-hover:scale-105" loading="lazy" /></div>
            <div class="p-5"><h3 class="font-display text-xl font-semibold text-ocean transition group-hover:text-gold">{e(t)} →</h3><p class="mt-1 text-sm text-ink/65">{e(d)}</p></div>
          </a>''' for f, img, t, d in cards if f != current)
    return f'''    <section class="bg-ocean-light/60 py-20" aria-labelledby="related-title">
      <div class="mx-auto max-w-7xl px-5 lg:px-8">
        {section_head("More in Essaouira", "Explore our other activities", hid="related-title")}
        <div class="mt-12 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">{out}</div>
      </div>
    </section>
'''


SCRIPT = f'''  <script>
    document.addEventListener('DOMContentLoaded', () => {{
      const WA = '{WA}';
      document.querySelectorAll('.js-wa-link').forEach(a => {{
        a.href = `https://wa.me/${{WA}}?text=${{encodeURIComponent("Hi Essaouira Wing Foil School! I'd like some information.")}}`;
      }});

      const header = document.getElementById('site-header');
      const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 40);
      onScroll();
      window.addEventListener('scroll', onScroll, {{ passive: true }});

      const toggle = document.getElementById('menu-toggle');
      const menu = document.getElementById('mobile-menu');
      toggle.addEventListener('click', () => {{
        const open = menu.classList.toggle('hidden') === false;
        toggle.setAttribute('aria-expanded', String(open));
      }});

      document.querySelectorAll('a[href^="#"]').forEach(link => {{
        link.addEventListener('click', ev => {{
          const id = link.getAttribute('href');
          const target = id.length > 1 && document.querySelector(id);
          if (!target) return;
          ev.preventDefault();
          menu.classList.add('hidden');
          window.scrollTo({{ top: target.getBoundingClientRect().top + window.scrollY - header.offsetHeight, behavior: 'smooth' }});
        }});
      }});

      const select = document.getElementById('f-service');
      const detail = document.getElementById('f-detail');
      document.querySelectorAll('.book-btn').forEach(btn => btn.addEventListener('click', () => {{
        const s = (btn.dataset.service || '').toLowerCase();
        if (!select || !s) return;
        if (s.includes('kite')) select.value = 'Kitesurf Lessons';
        else if (s.includes('surf')) select.value = 'Surf Lessons';
        else if (s.includes('rental')) select.value = 'Wing Foil Rental';
        else if (s.includes('package')) select.value = 'Wing Foil Packages';
        else if (s.includes('wing')) select.value = 'Wing Foil Lessons';
        else select.value = select.querySelector('option[selected]').value;
        if (detail) detail.value = btn.dataset.service;
      }}));

      const revealEls = document.querySelectorAll('.reveal');
      if ('IntersectionObserver' in window) {{
        const io = new IntersectionObserver(entries => entries.forEach(en => {{
          if (en.isIntersecting) {{ en.target.classList.add('is-visible'); io.unobserve(en.target); }}
        }}), {{ threshold: 0.08, rootMargin: '0px 0px -40px 0px' }});
        revealEls.forEach(el => io.observe(el));
      }} else revealEls.forEach(el => el.classList.add('is-visible'));

      let openFaq = null;
      document.querySelectorAll('#faq .faq-item').forEach(item => {{
        const btn = item.querySelector('.faq-btn');
        btn.addEventListener('click', () => {{
          const isOpen = openFaq === item;
          if (openFaq) {{ openFaq.classList.remove('open'); openFaq.querySelector('.faq-btn').setAttribute('aria-expanded', 'false'); openFaq = null; }}
          if (!isOpen) {{ item.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); openFaq = item; }}
        }});
      }});

      (() => {{
        const prev = document.getElementById('faq-prev');
        const next = document.getElementById('faq-next');
        const label = document.getElementById('faq-page-label');
        const dotsWrap = document.getElementById('faq-dots');
        if (!faqItems.length || !prev || !next) return;
        const perPage = 5;
        const total = Math.ceil(faqItems.length / perPage);
        let page = 0;
        dotsWrap.innerHTML = Array.from({{ length: total }}, (_, i) => `<button type="button" class="h-2 rounded-full transition" aria-label="Go to FAQ slide ${{i + 1}}"></button>`).join('');
        const dots = Array.from(dotsWrap.querySelectorAll('button'));
        const render = () => {{
          faqItems.forEach((el, i) => el.classList.toggle('hidden', i < page * perPage || i >= (page + 1) * perPage));
          label.textContent = `Slide ${{page + 1}} / ${{total}}`;
          prev.disabled = page === 0;
          next.disabled = page === total - 1;
          dots.forEach((d, i) => {{ d.className = `h-2 rounded-full transition ${{i === page ? 'w-5 bg-gold' : 'w-2 bg-ink/20 hover:bg-ocean'}}`; }});
        }};
        prev.addEventListener('click', () => {{ if (page > 0) {{ page--; render(); }} }});
        next.addEventListener('click', () => {{ if (page < total - 1) {{ page++; render(); }} }});
        dots.forEach((d, i) => d.addEventListener('click', () => {{ page = i; render(); }}));
        render();
      }})();

      (() => {{
        const btns = Array.from(document.querySelectorAll('.gallery-item'));
        const lb = document.getElementById('gallery-lightbox');
        if (!btns.length || !lb) return;
        const img = document.getElementById('lb-img');
        const cap = document.getElementById('lb-caption');
        const cnt = document.getElementById('lb-count');
        let cur = 0;
        const show = i => {{
          cur = (i + btns.length) % btns.length;
          const im = btns[cur].querySelector('img');
          img.src = im.src; img.alt = im.alt; cap.textContent = im.alt;
          cnt.textContent = `${{cur + 1}} / ${{btns.length}}`;
          lb.classList.remove('hidden'); lb.classList.add('flex');
          document.body.style.overflow = 'hidden';
        }};
        const close = () => {{ lb.classList.add('hidden'); lb.classList.remove('flex'); document.body.style.overflow = ''; }};
        btns.forEach((b, i) => b.addEventListener('click', () => show(i)));
        document.getElementById('lb-close').addEventListener('click', close);
        document.getElementById('lb-prev').addEventListener('click', () => show(cur - 1));
        document.getElementById('lb-next').addEventListener('click', () => show(cur + 1));
        lb.addEventListener('click', ev => {{ if (ev.target === lb) close(); }});
        document.addEventListener('keydown', ev => {{
          if (lb.classList.contains('hidden')) return;
          if (ev.key === 'Escape') close();
          if (ev.key === 'ArrowLeft') show(cur - 1);
          if (ev.key === 'ArrowRight') show(cur + 1);
        }});
      }})();

      (() => {{
        const calc = document.getElementById('pack-calc');
        if (!calc) return;
        const nightRate = +calc.dataset.nightRate || 20;
        const eur = n => '€' + Math.round(n).toLocaleString('en-US');
        const qs = s => calc.querySelector(s);
        calc.querySelectorAll('.calc-stepper').forEach(st => {{
          const inp = st.querySelector('.calc-qty');
          const lo = +st.dataset.min, hi = +st.dataset.max;
          const dec = st.querySelector('.calc-dec'), inc = st.querySelector('.calc-inc');
          const sync = () => {{ dec.disabled = +inp.value <= lo; inc.disabled = +inp.value >= hi; }};
          dec.addEventListener('click', () => {{ inp.value = Math.max(lo, +inp.value - 1); sync(); update(); }});
          inc.addEventListener('click', () => {{ inp.value = Math.min(hi, +inp.value + 1); sync(); update(); }});
          sync();
        }});
        let quote = [];
        const update = () => {{
          const guests = +qs('input[name="calc-guests"]').value;
          const enforceMin = sel => {{
            const inputs = Array.from(calc.querySelectorAll(sel));
            inputs.forEach(i => {{ i.disabled = guests < (+i.dataset.min || 1); }});
            const cur = qs(sel + ':checked');
            if (!cur || cur.disabled) {{
              const ok = inputs.find(i => !i.disabled);
              if (ok) ok.checked = true;
            }}
          }};
          enforceMin('.calc-format');
          enforceMin('.calc-room');

          const fm = qs('.calc-format:checked');
          const rm = qs('.calc-room:checked');
          const sp = +fm.dataset.sprice;
          calc.querySelectorAll('.calc-pack').forEach(inp => {{
            const pp = (+inp.dataset.nights * nightRate) + (+inp.dataset.sessions * sp);
            inp.parentElement.querySelector('.calc-pack-price').textContent = eur(pp);
          }});

          const pk = qs('.calc-pack:checked');
          const nights = +pk.dataset.nights, sessions = +pk.dataset.sessions, hours = +pk.dataset.hours;
          const stayCost = nights * nightRate * guests;
          const lessonCost = sessions * sp * guests;
          const lines = [
            [`${{rm.dataset.label}} (${{nights}} nights × €${{nightRate}} × ${{guests}})`, stayCost],
            [`${{fm.dataset.label}} lessons (${{sessions}} × 2h = ${{hours}}h × €${{sp}} × ${{guests}})`, lessonCost],
          ];
          calc.querySelectorAll('.calc-extra').forEach(x => {{
            const qty = x.dataset.kind === 'check' ? (x.checked ? 1 : 0) : +x.querySelector('.calc-qty').value;
            if (!qty) return;
            const u = x.dataset.unit;
            const mult = u === 'group' ? 1 : u === 'guest_night' ? guests * nights : guests;
            const qtyTxt = x.dataset.kind === 'qty' ? `${{qty}} × ` : '';
            const multTxt = u === 'group' ? '' : u === 'guest_night' ? ` (${{nights}} nights × ${{guests}})` : ` (× ${{guests}})`;
            lines.push([`${{qtyTxt}}${{x.dataset.label}}${{multTxt}}`, +x.dataset.price * qty * mult]);
          }});
          const total = lines.reduce((s, l) => s + l[1], 0);
          qs('#calc-title').textContent = `${{nights}} nights + ${{hours}}h wing foil`;
          qs('#calc-sub').textContent = `${{guests}} guest${{guests > 1 ? 's' : ''}} · ${{fm.dataset.label}} · ${{rm.dataset.label}}`;
          qs('#calc-lines').innerHTML = lines.map(([l, v]) => `<li class="flex justify-between gap-4"><span class="text-white/75">${{l}}</span><span class="shrink-0 font-semibold">${{eur(v)}}</span></li>`).join('');
          qs('#calc-total').textContent = eur(total);
          qs('#calc-pp').textContent = guests > 1 ? `${{eur(total / guests)}} per guest` : 'Riad · breakfast · 2027 gear included';
          quote = ['Hello Essaouira Wing Foil School! 🌊', '', '*Wing Foil Package Quote*',
            `• Guests: ${{guests}}`,
            ...lines.map(([l, v]) => `• ${{l}}: ${{eur(v)}}`), '', `*Estimated total: ${{eur(total)}}*`, '', 'My dates: '];
          const detail = document.getElementById('f-detail');
          if (detail) detail.value = `${{pk.dataset.label}} · ${{guests}} guest(s) · ${{fm.dataset.label}} · ${{rm.dataset.label}} · est. ${{eur(total)}}`;
          const people = document.querySelector('#booking-form [name="people"]');
          if (people) people.value = guests >= 5 ? '5+' : String(guests);
        }};
        calc.addEventListener('change', update);
        qs('#calc-wa').addEventListener('click', () => window.open(`https://wa.me/${{WA}}?text=${{encodeURIComponent(quote.join('\\n'))}}`, '_blank', 'noopener'));
        qs('#calc-book').addEventListener('click', () => {{ const s = document.getElementById('f-service'); if (s) s.value = 'Wing Foil Packages'; }});
        update();
      }})();

      const form = document.getElementById('booking-form');
      if (form) form.addEventListener('submit', ev => {{
        ev.preventDefault();
        if (form.elements.company.value) return;
        const name = form.elements.name.value.trim();
        const date = form.elements.date.value;
        const checks = [['name', name.length >= 2], ['date', date.length > 0]];
        let ok = true;
        checks.forEach(([f, valid]) => {{ form.querySelector(`[data-err="${{f}}"]`).classList.toggle('hidden', valid); if (!valid) ok = false; }});
        if (!ok) return;
        const nice = new Date(date + 'T12:00:00').toLocaleDateString('en-GB', {{ weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' }});
        const message = form.elements.message.value.trim();
        const lines = [
          'Hello Essaouira Wing Foil School! 🌊', '', '*New Booking Request*',
          `• Full Name: ${{name}}`,
          `• Activity: ${{form.elements.service.value}}`,
          detail && detail.value ? `• Selected Option: ${{detail.value}}` : null,
          `• Preferred Date: ${{nice}}`,
          `• Number of People: ${{form.elements.people.value}}`,
          message ? `• Message: ${{message}}` : null,
        ].filter(l => l !== null);
        window.open(`https://wa.me/${{WA}}?text=${{encodeURIComponent(lines.join('\\n'))}}`, '_blank', 'noopener');
        const status = document.getElementById('form-status');
        status.textContent = 'Opening WhatsApp with your booking details — tap Send to confirm with our team!';
        status.classList.remove('hidden');
      }});
    }});
  </script>
  <script src="assets/js/lang.js" defer></script>
</body>
</html>
'''


def page(p, body):
    return head(p) + header(p["file"]) + '\n  <main>\n' + body + '  </main>\n\n' + footer() + SCRIPT
