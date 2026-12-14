#!/usr/bin/env python3
"""Build the English address of the guide page from the Spanish one.

WhatsApp, LinkedIn and other link previews read fixed <meta> tags and do not
run JavaScript, so ?lang=en cannot change the preview. The English version
therefore needs its own address with English tags:

  docs/venezuela-economica-2027/index.html   (Spanish address, the source)
  docs/venezuelas-economy-2027/index.html    (English address, generated)

Both pages hold the same bilingual content; only the default language and the
preview tags differ. Run this after every edit to the Spanish guide page:

  python3 scripts/build-en-guide.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "docs"
SRC = ROOT / "venezuela-economica-2027" / "index.html"
DST = ROOT / "venezuelas-economy-2027" / "index.html"
SITE = "https://venezuelapetrolera2027.github.io/"

REPLACEMENTS = [
    ('<html lang="es">', '<html lang="en">'),
    ("<title>Venezuela Económica 2027 · Dinero, petróleo, deuda y escenarios — Descarga gratuita</title>",
     "<title>Venezuela’s Economy 2027 · Money, Petroleum, Debt and Scenarios — Free download</title>"),
    ('<meta name="description" content="Descarga gratuita de Venezuela Económica 2027 · Guía de referencia, de Oswaldo Gómez Aracil (OGA): dinero e inflación, ingresos petroleros y deuda, plan Venezuela Renace y escenarios de PIB 2022–2036. PDF en español e inglés.">',
     '<meta name="description" content="Free download of Venezuela’s Economy 2027 · Reference Guide by Oswaldo Gómez Aracil (OGA): money and inflation, oil revenue and debt, the Venezuela Renace plan and GDP scenarios 2022–2036. PDF in English and Spanish.">'),
    (f'<link rel="canonical" href="{SITE}venezuela-economica-2027/">',
     f'<link rel="canonical" href="{SITE}venezuelas-economy-2027/">'),
    ('<meta property="og:locale" content="es_ES">', '<meta property="og:locale" content="en_US">'),
    ('<meta property="og:locale:alternate" content="en_US">', '<meta property="og:locale:alternate" content="es_ES">'),
    ('<meta property="og:title" content="Venezuela Económica 2027 · Dinero, petróleo, deuda y escenarios">',
     '<meta property="og:title" content="Venezuela’s Economy 2027 · Money, Petroleum, Debt and Scenarios">'),
    ('<meta property="og:description" content="Guía de referencia de Oswaldo Gómez Aracil (OGA). Descarga gratuita en PDF, en español e inglés.">',
     '<meta property="og:description" content="Reference guide by Oswaldo Gómez Aracil (OGA). Free PDF download in English and Spanish.">'),
    (f'<meta property="og:url" content="{SITE}venezuela-economica-2027/">',
     f'<meta property="og:url" content="{SITE}venezuelas-economy-2027/">'),
    (f'<meta property="og:image" content="{SITE}assets/img/og-eco.jpg">',
     f'<meta property="og:image" content="{SITE}assets/img/og-eco-en.jpg">'),
    # Default to English on this address; ?lang=es still switches it.
    ("      if (q) l = q[1];\n      else { try { l = localStorage.getItem('lang'); } catch (e) {} }\n      if (l !== 'es' && l !== 'en') {\n        var langs = navigator.languages || [navigator.language || 'es'];\n        l = /^es\\b/i.test(langs[0] || '') ? 'es' : (/^en\\b/i.test(langs[0] || '') ? 'en' : 'es');\n      }",
     "      l = q ? q[1] : 'en';  // English address: English unless ?lang=es"),
    ('<a class="nav-pub back" href="../">', '<a class="nav-pub back" href="../?lang=en">'),
]


def main():
    html = SRC.read_text(encoding="utf-8")
    for old, new in REPLACEMENTS:
        if html.count(old) != 1:
            raise SystemExit(f"Expected exactly one match in {SRC.name} for:\n  {old[:90]}")
        html = html.replace(old, new)
    DST.parent.mkdir(parents=True, exist_ok=True)
    DST.write_text(html, encoding="utf-8")
    print(f"wrote {DST.relative_to(ROOT.parent)}")


if __name__ == "__main__":
    main()
