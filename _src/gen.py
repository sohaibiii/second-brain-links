# -*- coding: utf-8 -*-
"""Render the five Voice Planner pages in each app language and the shared 404.
Run python3 _src/gen.py from the site root after editing a catalogue, the site
stylesheet or an asset. All fonts are local and the site needs no JavaScript.
"""
import importlib
import os
import re
import sys
import html
import hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
sys.path.insert(0, HERE)

BASE = "/second-brain-links"
SITE = "https://sohaibiii.github.io" + BASE
APP = "Voice Planner"
COMPANY = "TOPSOL"
EMAIL = "support@getvoiceplanner.com"
PRODUCT = "https://getvoiceplanner.com"
VISIT = {
    "en": "Explore Voice Planner", "de": "Voice Planner entdecken",
    "fr": "Découvrir Voice Planner", "es": "Descubre Voice Planner",
    "ja": "Voice Planner を見る", "ko": "Voice Planner 둘러보기",
    "pt-BR": "Conheça o Voice Planner", "zh-Hans": "了解 Voice Planner",
}
YEAR = "2026"

APP_STORE_URL = "https://apps.apple.com/app/id6821703799"

# Keep these in the same order as AppLanguage.
LANGUAGES = [
    ("en", ""),
    ("de", "/de"),
    ("es", "/es"),
    ("fr", "/fr"),
    ("ja", "/ja"),
    ("ko", "/ko"),
    ("pt-BR", "/pt-BR"),
    ("zh-Hans", "/zh-Hans"),
]

NATIVE_NAME = {
    "en": "English",
    "de": "Deutsch",
    "es": "Español",
    "fr": "Français",
    "ja": "日本語",
    "ko": "한국어",
    "pt-BR": "Português (Brasil)",
    "zh-Hans": "简体中文",
}

# What goes in <html lang> and hreflang. The catalogue codes are already valid
# BCP 47 tags — "pt-BR" carries its region and "zh-Hans" its script.
HTML_LANG = {code: code for code, _ in LANGUAGES}

PAGE_PATH = {
    "support": "/",
    "about": "/about/",
    "privacy": "/privacy/",
    "terms": "/terms/",
    "data": "/delete-data/",
}
PAGE_FILE = {
    "support": "index.html",
    "about": "about/index.html",
    "privacy": "privacy/index.html",
    "terms": "terms/index.html",
    "data": "delete-data/index.html",
}
NAV_ORDER = ["support", "about", "privacy", "terms", "data"]

# The cards each long page is made of, in order. The identifier is the anchor,
# the table of contents, and the two copy keys (`<prefix>.<id>.h` and `.b`).
SUPPORT_CARDS = ["how", "requirements", "start", "faq", "trouble", "contact"]
PRIVACY_CARDS = [
    "summary", "collect", "device", "ai", "sync", "account", "voice",
    "connected", "permissions", "purchases", "third", "retention", "delete", "rights",
    "children", "transfers", "changes", "contact",
]
TERMS_CARDS = [
    "acceptance", "who", "what", "account", "content", "ai", "cloud",
    "subscriptions", "licence", "use", "termination", "warranty", "apple",
    "changes", "law", "contact",
]
DATA_CARDS = ["where", "export", "local", "account", "subscription", "email"]
ABOUT_FEATURES = ["f1", "f2", "f3", "f4", "f5", "f6"]

E = lambda s: html.escape(s, quote=True)
CUR = ' aria-current="page"'

# ---------------------------------------------------------------------------
# Chrome
# ---------------------------------------------------------------------------

def asset(name):
    """Give changed assets a new URL, including icons cached by mobile browsers."""
    with open(os.path.join(os.path.dirname(HERE), name), "rb") as f:
        revision = hashlib.sha256(f.read()).hexdigest()[:10]
    return f"{BASE}/{name}?v={revision}"


ICONS = {
    "help": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M9 9a3 3 0 1 1 4.6 2.5C12 12.4 12 13 12 14M12 17h.01"/></svg>',
    "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" aria-hidden="true"><path d="M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14"/></svg>',
    "tune": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><path d="M3 7h3m5 0h10M3 17h10m5 0h3"/><circle cx="8.5" cy="7" r="2.5"/><circle cx="15.5" cy="17" r="2.5"/></svg>',
    "mic": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>',
    "sparkle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l1.8 4.9L18.7 9.7l-4.9 1.8L12 16.4l-1.8-4.9L5.3 9.7l4.9-1.8L12 3z"/><path d="M18.5 16.5l.7 1.9 1.9.7-1.9.7-.7 1.9-.7-1.9-1.9-.7 1.9-.7.7-1.9z"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M9 10h6M9 14h4"/></svg>',
    "calendar": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l4 4L19 6"/></svg>',
    "undo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 14L4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7 3v5c0 5-3.5 8.5-7 10-3.5-1.5-7-5-7-10V6l7-3z"/></svg>',
    "lock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>',
    "cloud": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.1 9.4 4.3 4.3 0 0 0 7 18z"/></svg>',
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/></svg>',
    "eye-off": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 3l18 18M10.6 10.6a2 2 0 0 0 2.8 2.8M9.9 5.1A10 10 0 0 1 12 5c5 0 8.5 4 9.5 7-.4 1.1-1.1 2.3-2 3.3M6.6 6.6C4.6 8 3.3 10 2.5 12c1 3 4.5 7 9.5 7 1.6 0 3-.4 4.3-1"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
    "trash": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/></svg>',
    "download": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>',
    "info": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg>',
    "apple": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.1-1.7-2.9-1.9-3.5-1.9-1.5-.2-2.9.9-3.7.9-.8 0-1.9-.9-3.2-.8-1.6 0-3.1 1-4 2.4-1.7 3-.4 7.3 1.2 9.7.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.2-.8s1.9.8 3.2.8 2.1-1.2 2.9-2.4c.9-1.4 1.3-2.7 1.3-2.8-.1 0-2.5-1-2.5-3.8zM14 5.5c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1.1.1 2.2-.6 2.8-1.4z"/></svg>',
    "widget": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><rect x="13" y="13" width="8" height="8" rx="2"/></svg>',
    "bell": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15L6 16z"/><path d="M10 21h4"/></svg>',
    "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.7 3.8 9S14.5 18.4 12 21c-2.5-2.6-3.8-5.7-3.8-9S9.5 5.6 12 3z"/></svg>',
    "share": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/></svg>',
    "quote": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 7h4v4c0 3-1.5 5-4 6M15 7h4v4c0 3-1.5 5-4 6"/></svg>',
}


def copy_for(code):
    """The catalogue for one language, with English behind it.

    A key that has not been translated yet renders as English — the same rule
    the app follows, and for the same reason: a missing translation must read
    as a sentence, never as an identifier.
    """
    english = importlib.import_module("words.en").COPY
    if code == "en":
        return dict(english)
    module = importlib.import_module("words." + code.replace("-", "_"))
    merged = dict(english)
    merged.update(module.COPY)
    return merged


# The app's own labels for the places this site sends people, one `{K_name}`
# placeholder each. The words come from `k.<name>` in each catalogue, which are
# copied from SecondBrain/Localizable.xcstrings so a page never tells somebody
# to tap a button whose label reads differently on their screen.
APP_TERMS = (
    "settings", "cloud_choices", "account", "delete_account", "keep_account",
    "delete_local", "export", "share_export", "recently_deleted",
    "delete_permanently", "data_handled", "privacy_screen", "sync", "sync_now",
    "luna", "on_device", "language", "restore", "manage", "sign_out",
    "keep_recording", "retranscribe", "needs_review", "smart_org", "smart_fill", "quick",
    "ask", "calendars", "morning", "reminders", "spotlight", "device_only",
    "undo", "widgets", "connected_apps", "share_open_tasks",
)


def context(code, prefix, C):
    """Everything a copy string may interpolate with `{name}`."""
    ctx = dict(ICONS)
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    ctx.update(
        BASE=BASE, L=prefix, APP=APP, COMPANY=COMPANY, EMAIL=EMAIL, MAIL=mail, YEAR=YEAR,
        DATE=C["ui.date"],
    )
    k = lambda name: f'<kbd>{C["k." + name]}</kbd>'
    for name in APP_TERMS:
        ctx["K_" + name] = k(name)
    # The three paths people are sent down most often, assembled once so a
    # rename lands everywhere.
    ctx["DELETE_ACCOUNT"] = f'{k("settings")} → {k("cloud_choices")} → {k("delete_account")}'
    ctx["DELETE_LOCAL"] = f'{k("settings")} → {k("delete_local")}'
    ctx["EXPORT"] = f'{k("settings")} → {k("export")}'
    return ctx


def store_button(fmt):
    return f'<a class="btn primary" href="{E(APP_STORE_URL)}">{ICONS["apple"]} {fmt("ui.store_get")}</a>'


def hero(eyebrow, h1, sub, ctas="", meta="", mascot=False):
    art = (f'<img class="flight" src="{asset("flight.webp")}" alt="" width="2520" height="1080" fetchpriority="high">'
           if mascot else "")
    return (
        art
        + '<div class="in"><div class="copy">'
        + (f'<div class="eyebrow">{eyebrow}</div>' if eyebrow else "")
        + f'<h1>{h1}</h1><p class="sub">{sub}</p>'
        + (f'<div class="ctas">{ctas}</div>' if ctas else "")
        + (f'<p class="meta">{meta}</p>' if meta else "")
        + "</div></div>"
    )


def contents_link(section, title):
    icons = {"how": "book", "requirements": "phone", "start": "mic", "faq": "help",
             "trouble": "tune", "contact": "mail"}
    icon = ICONS[icons[section]] if section in icons else ""
    return f'<li><a href="#{E(section)}">{icon}<span>{title}</span></a></li>'


def page(code, prefix, key, title, description, hero_html, body, toc=None, canonical=""):
    """One rendered page, in one language."""
    C = copy_for(code)
    fmt = lambda k: C[k].format(**context(code, prefix, C))

    nav = "".join(
        f'<a href="{E(BASE + prefix + PAGE_PATH[n])}"{CUR if n == key else ""}>{fmt("nav." + n)}</a>'
        for n in NAV_ORDER
    )
    footnav = "".join(
        f'<a href="{E(BASE + prefix + PAGE_PATH[n])}">{fmt("nav." + n)}</a>' for n in NAV_ORDER
    )
    website = f'<a href="{PRODUCT}{prefix}/">{VISIT[code]}</a>'
    footnav = website + footnav
    # The same page in the seven other languages. 404 has no counterpart per
    # language — GitHub Pages serves one for the whole site — so its links point
    # at each language's front door instead.
    here = PAGE_PATH.get(key, "/")
    langs = "".join(
        f'<a href="{E(BASE + p + here)}" lang="{c}" hreflang="{c}"'
        f'{CUR if c == code else ""}>{E(NATIVE_NAME[c])}</a>'
        for c, p in LANGUAGES
    )
    alternates = "".join(
        f'<link rel="alternate" hreflang="{c}" href="{E(SITE + p + here)}">' for c, p in LANGUAGES
    ) + f'<link rel="alternate" hreflang="x-default" href="{E(SITE + here)}">'

    toc_html = ""
    grid_cls = "grid"
    if toc:
        grid_cls = "grid with-toc"
        items = "".join(contents_link(i, t) for i, t in toc)
        toc_html = (
            f'<aside class="toc" aria-label="{E(fmt("ui.toc"))}">'
            f'<div class="toc-index"><h2>{fmt("ui.toc")}</h2><ol>{items}</ol></div>'
            f'<details class="toc-small"><summary>{ICONS["book"]}{fmt("ui.toc")}</summary>'
            f'<ol>{items}</ol></details></aside>'
        )

    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[code]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{E(description)}">
<meta name="robots" content="{'noindex,follow' if key == '404' else 'index,follow'}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#F3F7FD">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0A1220">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(description)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{HTML_LANG[code].replace('-', '_')}">
<meta property="og:url" content="{E(SITE + prefix + canonical)}">
<meta property="og:image" content="{SITE}/voice-planner.jpg">
<link rel="canonical" href="{E(SITE + prefix + canonical)}">
{alternates}
<link rel="icon" href="{asset("favicon.png")}" sizes="64x64" type="image/png">
<link rel="apple-touch-icon" href="{asset("apple-touch-icon.png")}" sizes="180x180">
<title>{E(title)}</title>
<link rel="stylesheet" href="{asset("site.css")}">
</head>
<body class="page-{key}">
<a class="skip" href="#main-content">{fmt("ui.skip")}</a>
<header class="topbar">
  <div class="in">
    <a class="brand" href="{PRODUCT}{prefix}/"><img src="{asset("apple-touch-icon.png")}" alt="" width="44" height="44">{APP}</a>
    <nav class="pages" aria-label="{E(fmt("ui.pages"))}">{nav}</nav>
    <button class="picker" popovertarget="languages" aria-label="{E(fmt("ui.lang"))} · {E(NATIVE_NAME[code])}">{ICONS["globe"]}<span>{E(NATIVE_NAME[code])}</span></button>
    <button class="menu" popovertarget="site-menu" aria-label="{E(fmt("ui.pages"))}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
    <nav class="popup" id="site-menu" popover="auto" aria-label="{E(fmt("ui.pages"))}">{nav}</nav>
    <nav class="popup" id="languages" popover="auto" aria-label="{E(fmt("ui.lang"))}">{langs}</nav>
  </div>
</header>
<section class="hero">{hero_html}</section>
<main id="main-content"><div class="{grid_cls}">{toc_html}<div class="stack">{body}</div></div></main>
<footer><div class="in">
  <div class="signature"><img src="{asset("mascot.png")}" alt="" width="44" height="44"><span>© {YEAR} {APP} · {COMPANY}<br>{fmt("ui.rights")}</span></div>
  <div class="footer-links"><nav aria-label="{E(fmt("ui.footer"))}">{footnav}</nav><a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div></footer>
</body>
</html>
"""


def label_tables(fragment):
    """Give each cell of a table with a heading row the heading it sits under.

    On a phone the table stacks into one block per row, and the heading row is
    hidden; `data-label` keeps each value saying what it is, in the page's own
    language, without the words files having to repeat it.
    """
    def one(match):
        table = match.group(0)
        rows = re.findall(r"<tr>.*?</tr>", table, flags=re.S)
        if not rows or "<td" in rows[0]:
            return table
        heads = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th>(.*?)</th>", rows[0], flags=re.S)]
        out = table.replace(rows[0], rows[0].replace("<tr>", '<tr class="head">', 1), 1)
        for row in rows[1:]:
            cells = iter(heads)
            labelled = re.sub(r"<td>", lambda _: f'<td data-label="{E(next(cells, ""))}">', row)
            out = out.replace(row, labelled, 1)
        return out
    return re.sub(r"<table>.*?</table>", one, fragment, flags=re.S)


def section_content(body, section):
    if section == "faq":
        pairs = re.findall(r"<dt>(.*?)</dt>\s*<dd>(.*?)</dd>", body, flags=re.S)
        assert len(pairs) == body.count("<dt>") == body.count("<dd>") and pairs
        return '<div class="faq">' + "".join(
            f'<details><summary><span>{q}</span></summary><div>{a}</div></details>' for q, a in pairs
        ) + "</div>"
    return label_tables(body)


def cards(fmt, prefix, ids):
    return "".join(
        f'<section class="card" id="{i}"><h2>{fmt(f"{prefix}.{i}.h")}</h2>'
        f'{section_content(fmt(f"{prefix}.{i}.b"), i)}</section>'
        for i in ids
    )


def toc_of(fmt, prefix, ids):
    return [(i, fmt(f"{prefix}.{i}.h")) for i in ids]


# ---------------------------------------------------------------------------
# The five pages, assembled from whichever language's words
# ---------------------------------------------------------------------------

def render(code, prefix):
    C = copy_for(code)
    ctx = context(code, prefix, C)
    fmt = lambda k: C[k].format(**ctx)
    out = []

    def mk(key, title, desc, hero_html, body, toc=None):
        out.append((PAGE_FILE[key], page(code, prefix, key, title, desc, hero_html, body,
                                         toc, PAGE_PATH[key])))

    # Support
    mk("support", fmt("meta.support.title"), fmt("meta.support.desc"),
       hero("", fmt("s.h1"), fmt("s.sub"),
            store_button(fmt) + f'<a class="btn quiet" href="#faq">{ICONS["help"]}{fmt("s.cta")}</a>',
            fmt("s.meta"), mascot=True),
       cards(fmt, "s", SUPPORT_CARDS), toc_of(fmt, "s", SUPPORT_CARDS))

    # About
    features = "".join(
        f'<section class="card"><span class="tile">{ICONS[fmt(f"a.{f}.icon")]}</span>'
        f'<h3>{fmt(f"a.{f}.h")}</h3><p>{fmt(f"a.{f}.p")}</p></section>'
        for f in ABOUT_FEATURES
    )
    about_body = (
        f'<section class="card"><p class="lead">{fmt("a.lead")}</p></section>'
        f'<div class="features">{features}</div>'
        f'<section class="card" id="pricing"><h2>{fmt("a.price.h")}</h2>{fmt("a.price.b")}</section>'
        f'<section class="card" id="platform"><h2>{fmt("a.platform.h")}</h2>{fmt("a.platform.b")}</section>'
    )
    mk("about", fmt("meta.about.title"), fmt("meta.about.desc"),
       hero("", fmt("a.h1"), fmt("a.sub"),
            store_button(fmt)
            + f'<a class="btn quiet" href="{PRODUCT}{prefix}/">{VISIT[code]}</a>',
            fmt("a.meta"), mascot=True),
       about_body)

    # A translated policy is a courtesy; the English one is the agreement.
    stamp = f'<p class="stamp">{fmt("ui.last_updated")}</p>' + (
        f'<p class="stamp">{fmt("ui.prevails")}</p>' if code != "en" else "")

    # Privacy
    mk("privacy", fmt("meta.privacy.title"), fmt("meta.privacy.desc"),
       hero(fmt("p.eyebrow"), fmt("p.h1"), fmt("p.sub"), "", fmt("p.meta")),
       stamp + cards(fmt, "p", PRIVACY_CARDS),
       toc_of(fmt, "p", PRIVACY_CARDS))

    # Terms
    mk("terms", fmt("meta.terms.title"), fmt("meta.terms.desc"),
       hero(fmt("t.eyebrow"), fmt("t.h1"), fmt("t.sub"), "", fmt("t.meta")),
       stamp + cards(fmt, "t", TERMS_CARDS),
       toc_of(fmt, "t", TERMS_CARDS))

    # Your data
    mk("data", fmt("meta.data.title"), fmt("meta.data.desc"),
       hero(fmt("d.eyebrow"), fmt("d.h1"), fmt("d.sub"), "", fmt("d.meta")),
       cards(fmt, "d", DATA_CARDS), toc_of(fmt, "d", DATA_CARDS))

    return out


def render_404():
    """One 404 for the whole site — GitHub Pages serves the repo root's.

    English, because it is the one page that cannot know who is asking, and its
    language links go to each front door rather than to a page that isn't there.
    """
    C = copy_for("en")
    fmt = lambda k: C[k].format(**context("en", "", C))
    body = f'<section class="card"><p class="lead">{fmt("nf.b")}</p></section>'
    hero_html = hero(fmt("nf.eyebrow"), fmt("nf.h1"), fmt("nf.sub"),
                     f'<a class="btn primary" href="{BASE}/">{fmt("nf.cta")}</a>', mascot=True)
    return page("en", "", "404", fmt("meta.nf.title"), fmt("meta.nf.desc"),
                hero_html, body, None, "/404.html")


def sitemap():
    """Every URL, each one naming its counterparts.

    Without the alternates a search engine treats eight translations of the
    privacy policy as eight competing pages rather than one page in eight
    languages, and picks a winner on its own.
    """
    urls = []
    for key in NAV_ORDER:
        here = PAGE_PATH[key]
        alts = "".join(
            f'\n    <xhtml:link rel="alternate" hreflang="{c}" href="{SITE + p + here}"/>'
            for c, p in LANGUAGES
        ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE + here}"/>'
        for _, p in LANGUAGES:
            urls.append(f"  <url>\n    <loc>{SITE + p + here}</loc>{alts}\n  </url>")
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
        ' xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )


def write(rel, content):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", rel)


if __name__ == "__main__":
    for code, prefix in LANGUAGES:
        for rel, content in render(code, prefix):
            write(os.path.join(prefix.lstrip("/"), rel) if prefix else rel, content)
    write("404.html", render_404())
    write("sitemap.xml", sitemap())
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
