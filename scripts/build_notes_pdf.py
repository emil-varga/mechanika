#!/usr/bin/env python3
"""Reorder, normalize DPI (200 DPI A4), and merge handwritten mechanics note scans.

Outputs:
  - docs/mechanika_poznamky.pdf   (canonical single handout PDF with bookmarks)
  - mechanika_poznamky.pdf        (symlink -> docs/mechanika_poznamky.pdf)
  - scratch ordered page JPEGs    (optional, for transcription inspection)
"""

from __future__ import annotations

import io
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw
import pypdf

REPO_ROOT = Path(__file__).resolve().parent.parent
SCAN_DIR = REPO_ROOT / "poznamky"
OUT_PDF = REPO_ROOT / "docs" / "mechanika_poznamky.pdf"
ROOT_SYMLINK = REPO_ROOT / "mechanika_poznamky.pdf"

SCRATCH_DIR = Path(
    "/home/emil/.gemini/antigravity/brain/c71a5d8f-58ab-444c-a6f3-24325e2c07aa/scratch"
)
ORDERED_DIR = SCRATCH_DIR / "ordered_pages"
VERIFY_SHEET = SCRATCH_DIR / "ordered_corners_verify.jpg"

TARGET_DPI = 200.0
TARGET_W = 1654  # A4 210 mm at 200 DPI
TARGET_H = 2338  # A4 297 mm at 200 DPI
PDF_JPEG_QUALITY = 78
SCRATCH_JPEG_QUALITY = 88

# Exact 67-page ordering: (file_index_1_based, page_index_1_based, label)
# Pair 2: sheet 4 (DODATOK 17, DODATOK 17-2) placed after page 17 and before page 18.
# Pair 6: both sides of sheet 2 are marked (53); F11 p2 is 53a, F12 p4 is 53b.
# Pair 7: blank back page (F14 p1) is omitted.
PAGE_ORDER: list[tuple[int, int, str]] = [
    # Pair 1: pages 1..10
    (1, 1, "1"),
    (2, 5, "2"),
    (1, 2, "3"),
    (2, 4, "4"),
    (1, 3, "5"),
    (2, 3, "6"),
    (1, 4, "7"),
    (2, 2, "8"),
    (1, 5, "9"),
    (2, 1, "10"),
    # Pair 2: pages 11..17, Dodatek 17, Dodatek 17-2, 18..20
    (3, 1, "11"),
    (4, 6, "12"),
    (3, 2, "13"),
    (4, 5, "14"),
    (3, 3, "15"),
    (4, 4, "16"),
    (3, 5, "17"),
    (3, 4, "17a"),
    (4, 3, "17b"),
    (4, 2, "18"),
    (3, 6, "19"),
    (4, 1, "20"),
    # Pair 3: pages 21..30
    (5, 1, "21"),
    (6, 5, "22"),
    (5, 2, "23"),
    (6, 4, "24"),
    (5, 3, "25"),
    (6, 3, "26"),
    (5, 4, "27"),
    (6, 2, "28"),
    (5, 5, "29"),
    (6, 1, "30"),
    # Pair 4: pages 31..40
    (7, 1, "31"),
    (8, 5, "32"),
    (7, 2, "33"),
    (8, 4, "34"),
    (7, 3, "35"),
    (8, 3, "36"),
    (7, 4, "37"),
    (8, 2, "38"),
    (7, 5, "39"),
    (8, 1, "40"),
    # Pair 5: pages 41..50
    (9, 1, "41"),
    (10, 5, "42"),
    (9, 2, "43"),
    (10, 4, "44"),
    (9, 3, "45"),
    (10, 3, "46"),
    (9, 4, "47"),
    (10, 2, "48"),
    (9, 5, "49"),
    (10, 1, "50"),
    # Pair 6: pages 51..52, 53a, 53b, 54..59
    (11, 1, "51"),
    (12, 5, "52"),
    (11, 2, "53a"),
    (12, 4, "53b"),
    (11, 3, "54"),
    (12, 3, "55"),
    (11, 4, "56"),
    (12, 2, "57"),
    (11, 5, "58"),
    (12, 1, "59"),
    # Pair 7: pages 60..64 (F14 p1 blank omitted)
    (13, 1, "60"),
    (14, 3, "61"),
    (13, 2, "62"),
    (14, 2, "63"),
    (13, 3, "64"),
]

# Chapter bookmarks: (title, 0-based page index in merged PDF)
BOOKMARKS: list[tuple[str, int]] = [
    ("1. Úvod a fyzikální veličiny", 0),
    ("2. Vektory a souřadnicové soustavy", 3),
    ("3. Kinematika hmotného bodu", 6),
    ("4. Dynamika a neinerciální soustavy", 9),
    ("5. Práce, energie, srážky a disipace", 14),
    ("6. Gravitace a pohyb v centrálním poli", 19),
    ("7. Kmitání a spřažené oscilátory", 26),
    ("8. Soustava částic a tuhé těleso", 36),
    ("9. Mechanika kontinua a pružnost", 48),
    ("10. Mechanika tekutin", 54),
    ("11. Vlnění a akustika", 63),
]


def scan_filename(file_idx: int) -> Path:
    if file_idx == 1:
        return SCAN_DIR / "Scan_20261229.pdf"
    return SCAN_DIR / f"Scan_20261229 ({file_idx}).pdf"


def build_verify_sheet(corner_crops: list[tuple[int, str, Image.Image]]) -> None:
    cols = 8
    cell_w, cell_h = 190, 150
    rows = (len(corner_crops) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cell_w, rows * cell_h), (240, 240, 240))
    draw = ImageDraw.Draw(canvas)
    for i, (out_num, label, crop) in enumerate(corner_crops):
        r, c = divmod(i, cols)
        thumb = crop.copy()
        thumb.thumbnail((cell_w - 8, cell_h - 24))
        canvas.paste(thumb, (c * cell_w + 4, r * cell_h + 20))
        draw.rectangle([c * cell_w, r * cell_h, (c + 1) * cell_w, r * cell_h + 18], fill=(30, 30, 30))
        draw.text((c * cell_w + 4, r * cell_h + 3), f"#{out_num:02d} [{label}]", fill=(255, 255, 0))
    canvas.save(VERIFY_SHEET, quality=90)


def main() -> None:
    assert len(PAGE_ORDER) == 67, f"Expected 67 pages, got {len(PAGE_ORDER)}"
    save_scratch = "--no-scratch" not in sys.argv

    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    if save_scratch:
        ORDERED_DIR.mkdir(parents=True, exist_ok=True)
        for old in ORDERED_DIR.glob("page_*.jpg"):
            old.unlink()

    readers: dict[int, pypdf.PdfReader] = {}
    writer = pypdf.PdfWriter()
    corner_crops: list[tuple[int, str, Image.Image]] = []

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        for out_idx, (fidx, pno, label) in enumerate(PAGE_ORDER, start=1):
            path = scan_filename(fidx)
            if not path.exists():
                raise FileNotFoundError(f"Missing scan file: {path}")

            # Render exact page via pdftoppm at target pixel size (avoids pypdf 75 MB buffer guard on 600 DPI F1)
            prefix = tmp / f"p_{out_idx:02d}"
            subprocess.run(
                [
                    "pdftoppm",
                    "-png",
                    "-f",
                    str(pno),
                    "-l",
                    str(pno),
                    "-scale-to-x",
                    str(TARGET_W),
                    "-scale-to-y",
                    str(TARGET_H),
                    "-singlefile",
                    str(path),
                    str(prefix),
                ],
                check=True,
            )
            png_path = prefix.with_suffix(".png")
            with Image.open(png_path) as raw_im:
                im = raw_im.convert("RGB")
                if im.size != (TARGET_W, TARGET_H):
                    im = im.resize((TARGET_W, TARGET_H), Image.Resampling.LANCZOS)
            png_path.unlink(missing_ok=True)

            if save_scratch:
                im.save(
                    ORDERED_DIR / f"page_{out_idx:02d}_{label}.jpg",
                    format="JPEG",
                    quality=SCRATCH_JPEG_QUALITY,
                    optimize=True,
                )
                corner = im.crop((int(im.width * 0.72), 0, im.width, int(im.height * 0.16)))
                corner.thumbnail((220, 180))
                corner_crops.append((out_idx, label, corner))

            buf = io.BytesIO()
            im.save(buf, format="PDF", resolution=TARGET_DPI, quality=PDF_JPEG_QUALITY)
            buf.seek(0)
            single_reader = pypdf.PdfReader(buf)
            writer.add_page(single_reader.pages[0])

            if out_idx % 10 == 0 or out_idx == len(PAGE_ORDER):
                print(f"Processed {out_idx}/{len(PAGE_ORDER)} pages...", flush=True)

    writer.add_metadata(
        {
            "/Title": "Mechanika a kontinuum (NAFY001) – Ručně psané poznámky",
            "/Author": "Emil Varga",
            "/Subject": "Klasická mechanika a mechanika kontinua",
        }
    )

    for title, page_index in BOOKMARKS:
        writer.add_outline_item(title, page_index)

    with open(OUT_PDF, "wb") as f:
        writer.write(f)

    # Create/refresh root symlink pointing to docs/mechanika_poznamky.pdf
    if ROOT_SYMLINK.is_symlink() or ROOT_SYMLINK.exists():
        ROOT_SYMLINK.unlink()
    os.symlink("docs/mechanika_poznamky.pdf", ROOT_SYMLINK)

    if save_scratch and corner_crops:
        build_verify_sheet(corner_crops)
        print(f"Saved verification sheet: {VERIFY_SHEET}")

    size_mb = OUT_PDF.stat().st_size / (1024 * 1024)
    print(f"Wrote {OUT_PDF} ({size_mb:.2f} MB, {len(PAGE_ORDER)} pages)")
    print(f"Symlinked {ROOT_SYMLINK} -> docs/mechanika_poznamky.pdf")


if __name__ == "__main__":
    main()
