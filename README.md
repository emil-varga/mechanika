# Mechanika a kontinuum (NAFY001)

Přednáškové materiály ke kurzu **Mechanika a kontinuum (NAFY001)** na Matematicko-fyzikální fakultě Univerzity Karlovy (Emil Varga, akademický rok 2026/2027).

## Výstupní materiály

- **Jednotné PDF s ručně psanými poznámkami:** [`mechanika_poznamky.pdf`](mechanika_poznamky.pdf) (symlink na [`docs/mechanika_poznamky.pdf`](docs/mechanika_poznamky.pdf)) — 67 stran seřazených podle původního číslování (včetně `Dodatek 17`, `Dodatek 17-2` a obou stran označených `53`, bez prázdné zadní strany), sjednocených na **200 DPI** (formát A4, `1654 × 2338 px`) a opatřených záložkami kapitol.
- **Webová verze v češtině (GitHub Pages):** vygenerovaná ve složce [`docs/`](docs/) s rovnicemi sázenými přes KaTeX, ilustrativními SVG diagramy, vyhledáváním, tmavým režimem a odkazy na příslušné strany skenů i na Jupyter notebooky.

## Struktura repozitáře

- `poznamky/` — původní naskenované PDF soubory (nezměněné).
- `scripts/build_notes_pdf.py` — seřazení, normalizace DPI a sloučení skenů do `docs/mechanika_poznamky.pdf` (+ symlink v kořeni repozitáře).
- `scripts/build_site.py` — převod zdrojových kapitol v Markdownu na statický web ve složce `docs/` (vyžaduje `pandoc`).
- `site/chapters/` — editovatelné zdrojové texty 11 kapitol v češtině (`01-uvod-veliciny.md` až `11-vlneni.md`).
- `docs/` — kompletní statický web připravený k publikování přes GitHub Pages (`index.html`, `kapitola-*.html`, `assets/`, `.nojekyll`, `mechanika_poznamky.pdf`).
- `python/notebooks/` — doprovodné interaktivní Jupyter notebooky.
- `tex/` — LaTeXové zdrojové soubory skript.

## Opětovné vygenerování

Sloučené a normalizované PDF (vyžaduje `pdftoppm`, `python3`, `Pillow`, `pypdf`):

```bash
python3 scripts/build_notes_pdf.py
```

Statický web pro GitHub Pages (vyžaduje `pandoc` a `python3`):

```bash
python3 scripts/build_site.py
```

## Publikování na GitHub Pages

1. V repozitáři na GitHubu otevřete **Settings → Pages**.
2. V sekci **Build and deployment** nastavte **Source: Deploy from a branch**.
3. Zvolte větev **`main`** a složku **`/docs`**, poté klikněte na **Save**.

Soubor `docs/.nojekyll` zajistí, že GitHub Pages bude web servírovat přímo bez zpracování Jekyllem.
