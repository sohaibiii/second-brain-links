# second-brain-links

The pages Voice Planner's App Store listing points at, hosted with GitHub Pages at
https://sohaibiii.github.io/second-brain-links/

| Page | URL | App Store Connect field |
|---|---|---|
| Support | https://sohaibiii.github.io/second-brain-links/ | Support URL |
| About | https://sohaibiii.github.io/second-brain-links/about/ | Legacy marketing page |
| Privacy Policy | https://sohaibiii.github.io/second-brain-links/privacy/ | Privacy Policy URL (App Privacy) |
| Terms of Use (EULA) | https://sohaibiii.github.io/second-brain-links/terms/ | Linked from the app description and the paywall; optional custom EULA |
| Delete your data | https://sohaibiii.github.io/second-brain-links/delete-data/ | Linked from Privacy and Support; account-deletion help |

## Languages

Every page exists in the **eight languages Voice Planner ships in**. The language picker in the
header switches between them without leaving the page you are on. English lives at the root and
each other language under its own code, so `/de/privacy/` is the German privacy policy:

`en` · `/de` · `/es` · `/fr` · `/ja` · `/ko` · `/pt-BR` · `/zh-Hans`

Each localized support page links back to its matching product homepage at
https://getvoiceplanner.com/. Use those product homepages for App Store marketing URLs.
The existing support, privacy, terms and deletion paths should remain available for older releases.
Translated Privacy and Terms pages say that the
English version applies if a translation differs.

Each page declares `hreflang` alternates for all eight plus `x-default`, and `sitemap.xml` repeats
them, so search engines see one page in eight languages rather than eight competing pages.

Wording that names a screen in the app, such as <kbd>Settings</kbd> → <kbd>Cloud sync and AI choices</kbd> →
<kbd>Delete account and library</kbd>, is the `k.*` keys in each words file. Those are copied from the
app's own catalogue (`SecondBrain/Localizable.xcstrings` in the app repo), so a page never tells
somebody to tap a button whose label is written differently on their screen. If the app renames a
label, update the `k.*` value in every language.

## Content

The site uses Voice Planner’s current branding and retains the existing GitHub Pages path.
The support and marketing pages link to [the App Store listing](https://apps.apple.com/app/id6821703799).
Keep changes to privacy disclosures, effective dates and terms separate from visual updates.
When data handling changes, check the app, the Worker, and the published policies in every language.

## Editing

The page templates live in `_src/gen.py`. The eight catalogues live in `_src/words/`.
English is the fallback. The site uses local system fonts, the native language menu and
expandable FAQ sections. It does not load JavaScript, tracking pixels or third-party fonts.

Run the following commands from the repository root after changing a catalogue, template,
stylesheet or image. Commit the generated pages alongside their sources.

```sh
python3 _src/check.py
python3 _src/gen.py
python3 _src/check_site.py
```

The catalogue check compares keys, placeholders, links and balanced tags. The site check
covers all 40 localized pages and the shared 404, including internal links, anchors,
assets, canonical URLs and language alternates.

`site.css` follows the app's light and dark colors in `SecondBrain/DesignSystem/BrainTheme.swift`.
The navigation and Home Screen icon (`apple-touch-icon.png`, 180 px) and browser icon
(`favicon.png`, 64 px) come from `Branding/app-icon-master.png`. The footer uses
`Branding/brain-mascot.png`. The illustration in `flight.webp` and the share image in
`voice-planner.jpg` are exports of `AppStore/Header/Voice-Planner-Header.png`.
The generator adds a content hash to local icon, illustration and stylesheet URLs.

## Hosting

GitHub Pages serves the `main` branch from the repository root. `.nojekyll` turns off Jekyll so
`_src/` is published as-is and nothing is rewritten. `_src/` is public but harmless: it's the
source of these pages, with no keys or private data. `404.html` is served for any missing path.
