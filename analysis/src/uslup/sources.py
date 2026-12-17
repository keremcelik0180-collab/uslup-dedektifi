"""Ham metni indirme (fetch) ve işlenmiş metne dönüştürme (prepare).

    python -m uslup.sources fetch   [--eser ID ...]   # data/raw/<kaynak>/ + manifest.csv
    python -m uslup.sources prepare [--eser ID ...]   # data/processed/<eser_id>.txt

Kaynaklar:
- vikikaynak: `kaynak_kimlik` = " | " ile ayrılmış sayfa başlıkları (sırayla birleştirilir).
  Her sayfanın revizyon kimliği manifest'e yazılır; derlem aynı sürümle yeniden üretilebilir.
- elle: data/raw/elle/<eser_id>.txt (UTF-8 düz metin) elle konur; fetch onu indirmez. `kaynak_kimlik` =
  dolu satır aralığı ("p4-", "p2-40"); `[?]`, `[sayı X, s. Y]` ve not satırları docxtext kurallarıyla silinir.
- pdf : data/yerel/raw/pdf/<eser_id>.pdf elle konur; `kaynak_kimlik` = roman metninin sayfaları
  ("s24-34"). Ham dosyanın sha256'sı ilk prepare'de manifest'e yazılır.

Telif koruması: ölüm yılı kayıtlı değilse veya yazar kamu malı değilse fetch İNDİRMEZ.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

from .copyright import is_public_domain
from .metadata import Work, load_authors, load_works
from .fixes import apply_fixes, load_fixes
from .normalize import normalize_text
from .paths import DATA_DIR, ocr_cache_dir, processed_path, raw_path
from .pdftext import pages_to_text, parse_page_spec
from .wikitext import wikitext_to_text

API = "https://tr.wikisource.org/w/api.php"
USER_AGENT = "UslupDedektifi/0.1 (educational public-domain corpus; low request rate)"
REQUEST_DELAY_S = 2.0
MANIFEST_COLUMNS = ("eser_id", "dosya", "sha256", "indirilme", "revizyonlar")


def _api_get(params: dict[str, str]) -> dict:
    params = {**params, "format": "json", "formatversion": "2", "maxlag": "5"}
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers={"User-Agent": USER_AGENT})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                time.sleep(15 * (attempt + 1))
                continue
            raise
    raise RuntimeError("Vikikaynak istek sınırı aşıldı; daha sonra tekrar deneyin")


def page_titles(work: Work) -> list[str]:
    return [t.strip() for t in work.kaynak_kimlik.split("|") if t.strip()]


def fetch_vikikaynak(work: Work) -> list[dict]:
    pages = []
    for title in page_titles(work):
        d = _api_get({"action": "query", "prop": "revisions", "titles": title,
                      "rvprop": "ids|timestamp|content", "rvslots": "main"})
        p = d["query"]["pages"][0]
        if p.get("missing"):
            raise RuntimeError(f"{work.eser_id}: Vikikaynak'ta sayfa yok: {title}")
        rev = p["revisions"][0]
        pages.append({"başlık": p["title"], "revid": rev["revid"], "zaman": rev["timestamp"],
                      "wikitext": rev["slots"]["main"]["content"]})
        time.sleep(REQUEST_DELAY_S)
    return pages


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _load_manifest(path: Path) -> dict[str, dict[str, str]]:
    if not path.exists():
        return {}
    with path.open(encoding="utf-8", newline="") as f:
        return {r["eser_id"]: r for r in csv.DictReader(f)}


def _save_manifest(path: Path, rows: dict[str, dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=MANIFEST_COLUMNS, lineterminator="\n")
        w.writeheader()
        for k in sorted(rows):
            w.writerow(rows[k])


def cmd_fetch(data_dir: Path, only: set[str] | None, today: date) -> int:
    authors = load_authors(data_dir / "authors.csv")
    works = load_works(data_dir / "works.csv", authors)
    manifest_path = data_dir / "raw" / "manifest.csv"
    manifest = _load_manifest(manifest_path)
    status = 0
    for w in works.values():
        if only and w.eser_id not in only:
            continue
        if w.kaynak != "vikikaynak":
            continue
        a = authors[w.yazar_id]
        if a.olum is None or not is_public_domain(a.olum, today):
            print(f"ATLANDI {w.eser_id}: yazar kamu malı değil veya ölüm yılı yok (telif koruması)")
            continue
        path = raw_path(data_dir, w)
        if path.exists() and not only:
            print(f"var     {w.eser_id}")
            continue
        try:
            pages = fetch_vikikaynak(w)
        except Exception as e:  # noqa: BLE001 — tek eserin hatası diğerlerini durdurmaz
            print(f"HATA    {w.eser_id}: {e}", file=sys.stderr)
            status = 1
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(pages, ensure_ascii=False, indent=1), encoding="utf-8")
        manifest[w.eser_id] = {
            "eser_id": w.eser_id, "dosya": path.relative_to(data_dir).as_posix(), "sha256": _sha256(path),
            "indirilme": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "revizyonlar": " ".join(str(p["revid"]) for p in pages),
        }
        _save_manifest(manifest_path, manifest)
        print(f"indi    {w.eser_id}: {len(pages)} sayfa")
    return status


def raw_to_text(work: Work, raw: Path, data_dir: Path = DATA_DIR) -> str:
    if work.kaynak == "vikikaynak":
        pages = json.loads(raw.read_text(encoding="utf-8"))
        return "\n\n".join(wikitext_to_text(p["wikitext"]) for p in pages)
    if work.kaynak == "pdf":
        from pypdf import PdfReader

        reader = PdfReader(raw)
        wanted = parse_page_spec(work.kaynak_kimlik)
        if not wanted:
            raise ValueError(f"{work.eser_id}: kaynak_kimlik'te sayfa aralığı yok (ör. s24-34)")
        return pages_to_text([reader.pages[n - 1].extract_text() or "" for n in wanted])
    if work.kaynak == "pdf_ocr":
        from .ocr import ocr_pages

        wanted = parse_page_spec(work.kaynak_kimlik)
        if not wanted:
            raise ValueError(f"{work.eser_id}: kaynak_kimlik'te sayfa aralığı yok (ör. s24-34)")
        return pages_to_text(ocr_pages(raw, wanted, ocr_cache_dir(data_dir, work)))
    if work.kaynak == "docx":
        from .docxtext import docx_to_text

        return docx_to_text(raw, work.kaynak_kimlik)
    from .docxtext import plain_to_text

    return plain_to_text(raw.read_text(encoding="utf-8"), work.kaynak_kimlik)


def cmd_prepare(data_dir: Path, only: set[str] | None) -> int:
    authors = load_authors(data_dir / "authors.csv")
    works = load_works(data_dir / "works.csv", authors)
    manifest_path = data_dir / "raw" / "manifest.csv"
    manifest = _load_manifest(manifest_path)
    fixes = load_fixes(data_dir / "duzeltmeler.csv")
    status = 0
    for w in works.values():
        if only and w.eser_id not in only:
            continue
        raw = raw_path(data_dir, w)
        if not raw.exists():
            print(f"ham yok {w.eser_id}")
            continue
        m = manifest.get(w.eser_id)
        if m and m["sha256"] != _sha256(raw):
            print(f"HATA    {w.eser_id}: ham dosya manifest'teki sha256 ile uyuşmuyor (elle değiştirilmiş?)",
                  file=sys.stderr)
            status = 1
            continue
        if not m:  # elle konmuş dosya: ilk görüldüğü hâli kaydedilir
            manifest[w.eser_id] = {
                "eser_id": w.eser_id, "dosya": raw.relative_to(data_dir).as_posix(), "sha256": _sha256(raw),
                "indirilme": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "revizyonlar": "",
            }
            manifest_path.parent.mkdir(parents=True, exist_ok=True)
            _save_manifest(manifest_path, manifest)
        text = normalize_text(raw_to_text(w, raw, data_dir))
        text, applied = apply_fixes(text, fixes, w.eser_id)
        for fx, n in applied:
            print(f"        düzeltme {fx.tur} {fx.desen!r}: {n} kez")
        out = processed_path(data_dir, w)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8", newline="\n")
        print(f"hazır   {w.eser_id}")
    return status


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m uslup.sources")
    ap.add_argument("komut", choices=("fetch", "prepare"))
    ap.add_argument("--eser", nargs="*", help="yalnız bu eser_id'ler")
    ap.add_argument("--data", type=Path, default=DATA_DIR)
    args = ap.parse_args(argv)
    only = set(args.eser) if args.eser else None
    if args.komut == "fetch":
        return cmd_fetch(args.data, only, date.today())
    return cmd_prepare(args.data, only)


if __name__ == "__main__":
    raise SystemExit(main())
