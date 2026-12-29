#!/usr/bin/env python3
"""Build the Czech GitHub Pages site from site/chapters/*.md into docs/.

Uses pandoc to convert Markdown (+ tex_math_dollars, fenced_divs, pipe_tables, raw_html)
into clean standalone HTML5 pages rendered client-side with KaTeX.
"""

from __future__ import annotations

import html
import json
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_SRC = REPO_ROOT / "site" / "chapters"
DOCS_DIR = REPO_ROOT / "docs"
ASSETS_DIR = DOCS_DIR / "assets"

GITHUB_REPO_URL = "https://github.com/emil-varga/mechanika"
GITHUB_NB_BASE = f"{GITHUB_REPO_URL}/blob/main/python/notebooks"


@dataclass(frozen=True)
class Chapter:
    num: int
    src: str
    slug: str
    title: str
    short_title: str
    pages: str
    summary: str
    notebooks: tuple[tuple[str, str], ...] = ()


CHAPTERS: list[Chapter] = [
    Chapter(
        num=1,
        src="01-uvod-veliciny.md",
        slug="kapitola-01-uvod-veliciny.html",
        title="Úvod a fyzikální veličiny",
        short_title="Úvod a veličiny",
        pages="str. 1–3",
        summary="Vědecká metoda, rozdělení fyziky, veličiny a jednotky SI, rozměrová analýza a odhady řádů.",
    ),
    Chapter(
        num=2,
        src="02-vektory-souradnice.md",
        slug="kapitola-02-vektory-souradnice.html",
        title="Vektory a souřadnicové soustavy",
        short_title="Vektory a souřadnice",
        pages="str. 4–6",
        summary="Kartézské, cylindrické a sférické souřadnice, Kroneckerův a Levi-Civitův symbol, rotace a transformace souřadnic.",
        notebooks=(("02_souradnice.ipynb", "Souřadnicové soustavy"),),
    ),
    Chapter(
        num=3,
        src="03-kinematika.md",
        slug="kapitola-03-kinematika.html",
        title="Kinematika hmotného bodu",
        short_title="Kinematika",
        pages="str. 7–9",
        summary="Trajektorie, rychlost a zrychlení, tečná a normálová složka, pohyb po kružnici, polární souřadnice a plošná rychlost.",
        notebooks=(
            ("03_kinematika.ipynb", "Kinematika"),
            ("04_rotacni_pohyb.ipynb", "Rotační pohyb"),
        ),
    ),
    Chapter(
        num=4,
        src="04-dynamika.md",
        slug="kapitola-04-dynamika.html",
        title="Dynamika a neinerciální soustavy",
        short_title="Dynamika a neinerciální",
        pages="str. 10–14",
        summary="Newtonovy pohybové zákony, inerciální a rotující soustavy, Coriolisova a odstředivá síla, moment síly a hybnosti.",
        notebooks=(
            ("05_numericka_integrace.ipynb", "Numerická integrace"),
            ("06_sikmy_vrh_analyticky.ipynb", "Šikmý vrh analyticky"),
            ("07_sikmy_vrh_numericky.ipynb", "Šikmý vrh numericky"),
        ),
    ),
    Chapter(
        num=5,
        src="05-energie-srazky.md",
        slug="kapitola-05-energie-srazky.html",
        title="Práce, energie, srážky a disipace",
        short_title="Energie a srážky",
        pages="str. 15–17 + dodatky",
        summary="Práce a kinetická energie, konzervativní pole a potenciál, srážky, nekonzervativní síly, tření a odpor prostředí.",
        notebooks=(
            ("08_gradient.ipynb", "Gradient a potenciál"),
            ("09_pruzna_zrazka.ipynb", "Pružná srážka"),
        ),
    ),
    Chapter(
        num=6,
        src="06-gravitace-centralni-pole.md",
        slug="kapitola-06-gravitace-centralni-pole.html",
        title="Gravitace a pohyb v centrálním poli",
        short_title="Gravitace a Kepler",
        pages="str. 18–24",
        summary="Newtonův gravitační zákon, Cavendishův experiment, centrální pole, Keplerovy zákony, kuželosečky, kosmické rychlosti a slapové jevy.",
        notebooks=(
            ("10_gravitace.ipynb", "Gravitace a orbity"),
            ("11_slapove_javy.ipynb", "Slapové jevy"),
        ),
    ),
    Chapter(
        num=7,
        src="07-kmitani.md",
        slug="kapitola-07-kmitani.html",
        title="Kmitání a spřažené oscilátory",
        short_title="Kmitání a oscilátory",
        pages="str. 25–34",
        summary="Úloha dvou těles, malé kmity, harmonický oscilátor, tlumené a buzené kmity, rezonance, spřažené oscilátory a normální módy.",
        notebooks=(
            ("12_amoniak.ipynb", "Molekula amoniaku"),
            ("13_tlumene_kmity.ipynb", "Tlumené kmity"),
            ("14_Lissajousove_obrazce.ipynb", "Lissajousovy obrazce"),
        ),
    ),
    Chapter(
        num=8,
        src="08-tuhe-teleso.md",
        slug="kapitola-08-tuhe-teleso.html",
        title="Soustava částic a tuhé těleso",
        short_title="Tuhé těleso",
        pages="str. 35–46",
        summary="Těžiště, Königovy věty, raketová rovnice, moment setrvačnosti, Steinerova věta, tenzor setrvačnosti, Eulerovy rovnice a setrvačník.",
    ),
    Chapter(
        num=9,
        src="09-kontinuum-pruznost.md",
        slug="kapitola-09-kontinuum-pruznost.html",
        title="Mechanika kontinua a pružnost",
        short_title="Pružnost kontinua",
        pages="str. 47–53 (1)",
        summary="Tenzor napětí a deformace, Hookův zákon, moduly pružnosti, Lamého koeficienty, krut, ohyb a energie pružné deformace.",
    ),
    Chapter(
        num=10,
        src="10-tekutiny.md",
        slug="kapitola-10-tekutiny.html",
        title="Mechanika tekutin",
        short_title="Mechanika tekutin",
        pages="str. 53–60",
        summary="Hydrostatika, Pascalův a Archimedův zákon, rovnice kontinuity, Eulerova a Bernoulliho rovnice, viskozita a Navierovy–Stokesovy rovnice.",
    ),
    Chapter(
        num=11,
        src="11-vlneni.md",
        slug="kapitola-11-vlneni.html",
        title="Vlnění a akustika",
        short_title="Vlnění a akustika",
        pages="str. 61–64",
        summary="Vlnová rovnice, zvuk a decibely, Dopplerův jev, odraz vlnění, stojaté vlnění na struně a ve vzduchových sloupcích.",
    ),
]

ALL_NOTEBOOKS: list[tuple[str, str, int]] = [
    ("02_souradnice.ipynb", "Cylindrické a sférické souřadnice", 2),
    ("03_kinematika.ipynb", "Kinematika a trajektorie", 3),
    ("04_rotacni_pohyb.ipynb", "Rotační pohyb", 3),
    ("05_numericka_integrace.ipynb", "Numerická integrace pohybových rovnic", 4),
    ("06_sikmy_vrh_analyticky.ipynb", "Šikmý vrh – analytické řešení", 4),
    ("07_sikmy_vrh_numericky.ipynb", "Šikmý vrh – numerické řešení s odporem", 4),
    ("08_gradient.ipynb", "Gradient a potenciální pole", 5),
    ("09_pruzna_zrazka.ipynb", "Pružná srážka", 5),
    ("10_gravitace.ipynb", "Pohyb v gravitačním poli", 6),
    ("11_slapove_javy.ipynb", "Slapové jevy", 6),
    ("12_amoniak.ipynb", "Dvojitá potenciálová jáma (molekula amoniaku)", 7),
    ("13_tlumene_kmity.ipynb", "Tlumené a buzené kmity", 7),
    ("14_Lissajousove_obrazce.ipynb", "Lissajousovy obrazce", 7),
]

KATEX_HEAD = """  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>"""


def render_sidebar(active_slug: str | None) -> str:
    links = [
        f'<li><a href="index.html" class="{"active" if active_slug is None else ""}">'
        f'<span class="nav-num">⌂</span><span>Přehled kurzu</span></a></li>'
    ]
    for ch in CHAPTERS:
        cls = "active" if ch.slug == active_slug else ""
        links.append(
            f'<li><a href="{ch.slug}" class="{cls}">'
            f'<span class="nav-num">{ch.num}.</span>'
            f'<span>{html.escape(ch.short_title)}</span>'
            f'<span class="nav-pages">{html.escape(ch.pages.replace("str. ", "").replace(" + dodatky", "+").replace(" (1)", ""))}</span>'
            f"</a></li>"
        )
    nav_html = "\n        ".join(links)
    return f"""    <aside class="sidebar" id="sidebar" aria-label="Navigace kapitolami">
      <div class="search-box">
        <input type="search" id="search-input" data-index="assets/search-index.json" placeholder="Hledat v poznámkách…" aria-label="Hledat v poznámkách">
        <div class="search-results" id="search-results" hidden></div>
      </div>
      <div class="nav-group-title">Kapitoly</div>
      <ul class="sidebar-nav">
        {nav_html}
      </ul>
      <div class="sidebar-footer">
        <a class="sidebar-action" href="mechanika_poznamky.pdf" download>↓ Ručně psané poznámky (PDF)</a>
        <a class="sidebar-action" href="{GITHUB_REPO_URL}" target="_blank" rel="noopener">↗ Zdrojové kódy na GitHubu</a>
      </div>
    </aside>"""


def render_header() -> str:
    return """  <header class="site-header">
    <div class="header-left">
      <button class="icon-btn menu-btn" id="menu-toggle" type="button" aria-label="Otevřít menu">☰</button>
      <a class="brand" href="index.html">
        <span>Mechanika a kontinuum</span>
        <span class="brand-code">NAFY001</span>
      </a>
    </div>
    <div class="header-actions">
      <a class="header-pdf-btn" href="mechanika_poznamky.pdf" download>
        <span>↓</span><span class="header-pdf-text">PDF poznámky</span>
      </a>
      <button class="icon-btn" id="theme-toggle" type="button" aria-label="Přepnout barevný režim">☾ Tmavý</button>
    </div>
  </header>"""


def render_footer() -> str:
    return f"""      <footer class="site-footer">
        <span>Mechanika a kontinuum (NAFY001) · Emil Varga · Univerzita Karlova, MFF</span>
        <span>Přepsáno a přeloženo do češtiny z ručně psaných poznámek · <a href="{GITHUB_REPO_URL}" target="_blank" rel="noopener">GitHub</a></span>
      </footer>"""


def pandoc_convert(md_path: Path) -> str:
    cmd = [
        "pandoc",
        "--from=markdown+tex_math_dollars+pipe_tables+fenced_divs+raw_html",
        "--to=html5",
        "--katex",
        "--wrap=none",
        str(md_path),
    ]
    res = subprocess.run(cmd, check=True, capture_output=True, text=True)
    return res.stdout


def strip_tags(s: str) -> str:
    s = re.sub(r'<span class="page-ref">.*?</span>', "", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    # Clean common LaTeX macros in headings for readable search results
    for macro in ("mathrm", "mathbf", "vec", "bm", "boldsymbol", "text"):
        s = re.sub(rf"\\{macro}\{{([^}}]*)\}}", r"\1", s)
    s = re.sub(r"\\frac\{([^}]*)\}\{([^}]*)\}", r"\1/\2", s)
    s = s.replace("\\", "").replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", s).strip()


def extract_search_entries(ch: Chapter, body_html: str) -> list[dict[str, str]]:
    entries: list[dict[str, str]] = [
        {
            "title": f"{ch.num}. {ch.title}",
            "chapter": "Kapitola",
            "pages": ch.pages,
            "url": ch.slug,
            "snippet": ch.summary,
        }
    ]
    for m in re.finditer(r'<(h[23])\s+id="([^"]+)"[^>]*>(.*?)</\1>', body_html, re.DOTALL):
        title = strip_tags(m.group(3))
        if not title:
            continue
        entries.append(
            {
                "title": title,
                "chapter": f"Kapitola {ch.num}: {ch.short_title}",
                "pages": ch.pages,
                "url": f"{ch.slug}#{m.group(2)}",
                "snippet": "",
            }
        )
    return entries


def build_chapter_page(idx: int, ch: Chapter, body_html: str) -> str:
    # Remove duplicate leading <h1> if pandoc emitted one from markdown
    body_html = re.sub(r"^\s*<h1[^>]*>.*?</h1>\s*", "", body_html, count=1, flags=re.DOTALL)

    nb_badges = "".join(
        f'<a class="badge badge-nb" href="{GITHUB_NB_BASE}/{nb_file}" target="_blank" rel="noopener">Jupyter: {html.escape(nb_label)}</a>'
        for nb_file, nb_label in ch.notebooks
    )

    prev_html = ""
    if idx > 0:
        p = CHAPTERS[idx - 1]
        prev_html = (
            f'<a class="pager-card prev" href="{p.slug}">'
            f'<span class="pager-label">← Předchozí kapitola</span>'
            f'<span class="pager-title">{p.num}. {html.escape(p.title)}</span></a>'
        )
    else:
        prev_html = (
            '<a class="pager-card prev" href="index.html">'
            '<span class="pager-label">← Zpět</span>'
            '<span class="pager-title">Přehled kurzu</span></a>'
        )

    next_html = ""
    if idx + 1 < len(CHAPTERS):
        n = CHAPTERS[idx + 1]
        next_html = (
            f'<a class="pager-card next" href="{n.slug}">'
            f'<span class="pager-label">Další kapitola →</span>'
            f'<span class="pager-title">{n.num}. {html.escape(n.title)}</span></a>'
        )
    else:
        next_html = (
            '<a class="pager-card next" href="mechanika_poznamky.pdf" download>'
            '<span class="pager-label">Ke stažení ↓</span>'
            '<span class="pager-title">Kompletní skeny poznámek (PDF)</span></a>'
        )

    return f"""<!DOCTYPE html>
<html lang="cs">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{ch.num}. {html.escape(ch.title)} – Mechanika a kontinuum (NAFY001)</title>
  <meta name="description" content="{html.escape(ch.summary)}">
  <link rel="stylesheet" href="assets/style.css">
{KATEX_HEAD}
  <script defer src="assets/app.js"></script>
</head>
<body>
{render_header()}
  <div class="sidebar-backdrop" id="sidebar-backdrop"></div>
  <div class="layout">
{render_sidebar(ch.slug)}
    <main class="content-wrap">
      <article class="content">
        <div class="chapter-meta-bar">
          <span class="chapter-kicker">Kapitola {ch.num}</span>
          <span class="badge">Skeny: {html.escape(ch.pages)}</span>
          {nb_badges}
        </div>
        <h1>{ch.num}. {html.escape(ch.title)}</h1>
{body_html}
        <nav class="chapter-pager" aria-label="Navigace mezi kapitolami">
          {prev_html}
          {next_html}
        </nav>
      </article>
{render_footer()}
    </main>
    <aside class="toc-aside" aria-label="Na této stránce">
      <div class="toc-title">Na této stránce</div>
      <ul class="toc-list" id="toc-list"></ul>
    </aside>
  </div>
</body>
</html>
"""


def build_index_page(pdf_size_mb: float | None) -> str:
    size_label = f" ({pdf_size_mb:.1f} MB, 67 stran)" if pdf_size_mb else " (67 stran)"
    cards = []
    for ch in CHAPTERS:
        nb_line = ""
        if ch.notebooks:
            nb_line = f'<div class="chapter-card-nbs">📓 {len(ch.notebooks)} interaktivní notebook{"y" if 2 <= len(ch.notebooks) <= 4 else ("ů" if len(ch.notebooks) >= 5 else "")}</div>'
        cards.append(
            f'<a class="chapter-card" href="{ch.slug}">'
            f'<div class="chapter-card-top"><span class="chapter-card-num">Kapitola {ch.num}</span><span>{html.escape(ch.pages)}</span></div>'
            f'<div class="chapter-card-title">{html.escape(ch.title)}</div>'
            f'<div class="chapter-card-desc">{html.escape(ch.summary)}</div>'
            f"{nb_line}</a>"
        )
    cards_html = "\n          ".join(cards)

    ch_by_num = {ch.num: ch for ch in CHAPTERS}
    nb_rows = []
    for nb_file, nb_desc, ch_num in ALL_NOTEBOOKS:
        ch = ch_by_num[ch_num]
        nb_rows.append(
            f"<tr>"
            f'<td><a href="{GITHUB_NB_BASE}/{nb_file}" target="_blank" rel="noopener"><code>{html.escape(nb_file)}</code></a></td>'
            f"<td>{html.escape(nb_desc)}</td>"
            f'<td><a href="{ch.slug}">Kap. {ch.num}: {html.escape(ch.short_title)}</a></td>'
            f"</tr>"
        )
    nb_rows_html = "\n              ".join(nb_rows)

    return f"""<!DOCTYPE html>
<html lang="cs">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mechanika a kontinuum (NAFY001) – Přednáškové poznámky</title>
  <meta name="description" content="Přednáškové poznámky k předmětu Mechanika a kontinuum (NAFY001) na MFF UK v češtině.">
  <link rel="stylesheet" href="assets/style.css">
  <script defer src="assets/app.js"></script>
</head>
<body>
{render_header()}
  <div class="sidebar-backdrop" id="sidebar-backdrop"></div>
  <div class="layout no-toc">
{render_sidebar(None)}
    <main class="content-wrap">
      <div class="content">
        <section class="hero">
          <div class="hero-kicker">NAFY001 · Univerzita Karlova, MFF</div>
          <h1>Mechanika a kontinuum</h1>
          <p class="hero-lead">Přednáškové poznámky ke klasické mechanice hmotného bodu, soustavy částic, tuhého tělesa, pružnosti, mechaniky tekutin a vlnění. Všechny kapitoly jsou přepsány a přeloženy do češtiny z původních ručně psaných poznámek a doplněny interaktivními ilustracemi.</p>
          <p class="hero-meta">Přednášející: <strong>Emil Varga</strong> · <code>emil.varga@matfyz.cuni.cz</code> · Akademický rok 2026/2027</p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="{CHAPTERS[0].slug}">Začít číst od 1. kapitoly →</a>
            <a class="btn" href="mechanika_poznamky.pdf" download>↓ Stáhnout skeny poznámek PDF{size_label}</a>
          </div>
        </section>

        <h2>Obsah kapitol</h2>
        <div class="chapter-grid">
          {cards_html}
        </div>

        <h2>Interaktivní Jupyter notebooky</h2>
        <p>Součástí repozitáře jsou doprovodné Python/Jupyter notebooky demonstrující numerické simulace a vizualizace k jednotlivým tématům přednášek.</p>
        <table>
          <thead>
            <tr>
              <th>Notebook</th>
              <th>Téma</th>
              <th>Související kapitola</th>
            </tr>
          </thead>
          <tbody>
              {nb_rows_html}
          </tbody>
        </table>

        <h2>O těchto materiálech</h2>
        <div class="poznamka">
          <p><strong>Poznámka k číslování skenů:</strong> V každé kapitole jsou uvedeny odkazy ve tvaru <span class="page-ref">str. 18</span> odpovídající původním číslům v pravém horním rohu ručně psaných poznámek (včetně vložených dodatků <span class="page-ref">Dodatek 17</span>, <span class="page-ref">Dodatek 17-2</span> a obou stran označených číslem <span class="page-ref">str. 53</span>). Skeny byly sjednoceny na rozlišení 200 DPI (formát A4) a sloučeny do jediného souboru <a href="mechanika_poznamky.pdf" download><code>mechanika_poznamky.pdf</code></a>.</p>
        </div>
      </div>
{render_footer()}
    </main>
  </div>
</body>
</html>
"""


def main() -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / ".nojekyll").touch()

    search_index: list[dict[str, str]] = []
    built_count = 0

    for idx, ch in enumerate(CHAPTERS):
        md_path = SITE_SRC / ch.src
        if not md_path.exists():
            print(f"WARN: missing {md_path}, skipping", flush=True)
            continue
        body_html = pandoc_convert(md_path)
        page_html = build_chapter_page(idx, ch, body_html)
        (DOCS_DIR / ch.slug).write_text(page_html, encoding="utf-8")
        search_index.extend(extract_search_entries(ch, body_html))
        built_count += 1
        print(f"Built {ch.slug} from {ch.src}")

    pdf_path = DOCS_DIR / "mechanika_poznamky.pdf"
    pdf_size_mb = pdf_path.stat().st_size / (1024 * 1024) if pdf_path.exists() else None
    (DOCS_DIR / "index.html").write_text(build_index_page(pdf_size_mb), encoding="utf-8")
    (ASSETS_DIR / "search-index.json").write_text(
        json.dumps(search_index, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Built index.html and search-index.json ({len(search_index)} entries, {built_count}/{len(CHAPTERS)} chapters)")


if __name__ == "__main__":
    main()
