"""Check generated pages offline. Run python3 _src/check_site.py [site-directory]."""
from collections import Counter
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urljoin, urlsplit


BASE = "/second-brain-links/"
SITE = "https://sohaibiii.github.io" + BASE
HOST = urlsplit(SITE).netloc
STORE = "https://apps.apple.com/app/id6821703799"
LANGS = ("en", "de", "es", "fr", "ja", "ko", "pt-BR", "zh-Hans")
ROUTES = ("", "about/", "privacy/", "terms/", "delete-data/")
STALE = re.compile(r"Second\s+Brain|Coming\s+soon\s+to\s+the\s+App\s+Store", re.I)


def route(lang, section):
    return ("" if lang == "en" else lang + "/") + section


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.in_head = self.has_store_link = False
        self.lang = None
        self.ids = Counter()
        self.canonicals = []
        self.alternates = Counter()
        self.refs = []
        self.text = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = {key: value or "" for key, value in attrs}
        if tag == "html":
            self.lang = a.get("lang")
        if tag in ("head", "body"):
            self.in_head = tag == "head"
        if "id" in a:
            self.ids[a["id"]] += 1
        href = a.get("href", "")
        if tag == "a" and href == STORE:
            self.has_store_link = True
        if tag == "link" and self.in_head:
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonicals.append(href)
            if "alternate" in rel:
                self.alternates[a.get("hreflang", ""), href] += 1
        for key in ("href", "src", "poster"):
            if key in a:
                self.refs.append((tag, key, a[key]))
        for candidate in a.get("srcset", "").split(","):
            if candidate.strip() and "data:" not in a["srcset"]:
                self.refs.append((tag, "srcset", candidate.split()[0]))
        if tag == "meta" and a.get("property") == "og:image":
            self.refs.append((tag, "content", a.get("content", "")))

    def handle_data(self, data):
        self.text.append(data)

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False


def check(root):
    root = Path(root).resolve()
    errors, pages = [], {}
    expected = {route(lang, section): (lang, section)
                for lang in LANGS for section in ROUTES}
    # The shared 404 points its language switcher to each locale's Support page.
    expected["404.html"] = ("en", "")
    for path, (lang, section) in expected.items():
        file = root / (path if path == "404.html" else path + "index.html")
        name = file.relative_to(root)
        try:
            source = file.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{name}: {exc}")
            continue
        page = pages[file] = Page(source)
        if page.lang != lang:
            errors.append(f"{name}: expected html lang={lang}")
        if STALE.search(" ".join(page.text)) or STALE.search(unescape(source)):
            errors.append(f"{name}: outdated branding or App Store message")
        for ident, count in page.ids.items():
            if not ident or count > 1:
                errors.append(f"{name}: empty or repeated id {ident!r}")
        if page.canonicals != [SITE + path]:
            errors.append(f"{name}: expected one canonical link to {SITE + path} in head")
        wanted = Counter((code, SITE + route(code, section)) for code in LANGS)
        wanted["x-default", SITE + section] = 1
        if page.alternates != wanted:
            errors.append(f"{name}: incorrect head alternates, missing {list(wanted - page.alternates)}, "
                          f"unexpected {list(page.alternates - wanted)}")
        if path != "404.html" and section in ("", "about/") and not page.has_store_link:
            errors.append(f"{name}: missing App Store link to {STORE}")

    # Parse all pages first so an anchor may point to a later file.
    for file, page in pages.items():
        name = file.relative_to(root)
        for tag, attr, ref in page.refs:
            label = f"{name}: <{tag}> {attr}={ref!r}"
            try:
                url = urlsplit(urljoin(SITE + name.as_posix(), ref.strip()))
                if not ref.strip() or url.scheme == "javascript":
                    errors.append(label + " is not a valid link")
                    continue
                if url.netloc.lower() != HOST or url.scheme not in ("http", "https"):
                    if tag == "script":
                        errors.append(label + " is a third-party script")
                    continue
                if tag == "script" and url.scheme != "https":
                    errors.append(label + " is an insecure script")
                path = unquote(url.path)
                if not path.startswith(BASE):
                    errors.append(label + " is outside the site")
                    continue
                target = (root / path[len(BASE):]).resolve()
                target.relative_to(root)
                if target.is_dir():
                    target /= "index.html"
                if not target.is_file():
                    errors.append(label + " is missing")
                elif url.fragment and target.suffix == ".html":
                    if target not in pages or unquote(url.fragment) not in pages[target].ids:
                        errors.append(label + " has no matching id")
            except (ValueError, OSError) as exc:
                errors.append(f"{label}: {exc}")
    return errors


if __name__ == "__main__":
    directory = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[1]
    failures = check(directory)
    if failures:
        sys.exit("\n".join(failures))
    print("Checked 40 localized pages and 404.html offline.")
