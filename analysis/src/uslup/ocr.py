"""Taranmış PDF sayfalarını Tesseract ile metne çevirir (kaynak türü `pdf_ocr`).

Sayfa 300 dpi gri görüntüye çevrilir (PyMuPDF), `tesseract -l tur --psm 6` ile okunur. Çıktı sayfa başına
`data/yerel/ocr/<eser_id>/pNNN.txt` önbelleğine yazılır; aynı Tesseract sürümü ve dil verisiyle yeniden
üretilebilir. Kullanılan sürüm `_surum.txt` dosyasına kaydedilir. OCR hataları ham dosyaya dokunmadan
`data/duzeltmeler.csv` ile düzeltilir.

Yollar ortam değişkeniyle değiştirilebilir: USLUP_TESSERACT, USLUP_TESSDATA.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

TESSERACT = Path(os.environ.get("USLUP_TESSERACT", r"C:\Program Files\Tesseract-OCR\tesseract.exe"))
TESSDATA = Path(os.environ.get("USLUP_TESSDATA", str(Path.home() / "tessdata")))
DPI = 300
LANG = "tur"
PSM = "6"


def tesseract_version() -> str:
    out = subprocess.run([str(TESSERACT), "--version"], capture_output=True, text=True, check=True)
    return (out.stdout or out.stderr).splitlines()[0].strip()


def ocr_pages(pdf: Path, pages: list[int], cache: Path) -> list[str]:
    """1 tabanlı sayfa numaraları → sayfa metinleri (önbellekli)."""
    import pymupdf

    cache.mkdir(parents=True, exist_ok=True)
    version_file = cache / "_surum.txt"
    if not version_file.exists():
        version_file.write_text(f"{tesseract_version()} | -l {LANG} --psm {PSM} | {DPI} dpi\n", encoding="utf-8")
    doc = None
    texts = []
    for n in pages:
        txt = cache / f"p{n:03d}.txt"
        if not txt.exists():
            doc = doc or pymupdf.open(pdf)
            png = cache / f"p{n:03d}.png"
            doc[n - 1].get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY).save(png)
            try:
                subprocess.run([str(TESSERACT), str(png), str(txt.with_suffix("")), "--tessdata-dir", str(TESSDATA),
                                "-l", LANG, "--psm", PSM], check=True, capture_output=True)
            finally:
                png.unlink(missing_ok=True)
        texts.append(txt.read_text(encoding="utf-8"))
    return texts
