"""Derlemi sıfırdan üretir.

    python -m uslup.corpus build [--tarih YYYY-AA-GG] [--tur roman hikâye] [--min-kelime 60]

Girdi : data/authors.csv, data/works.csv, data/processed/<eser_id>.txt, data/yerel/processed/<eser_id>.txt
Çıktı : data/yerel/corpus_tam.csv       (TÜM pasajlar; eğitim bunu kullanır; git dışı)
        data/corpus.csv                 (yalnız paylaşımı 'açık' eserler; yayımlanan açık derlem)
        reports/derlem_ozeti.csv        (yazar × dönem: eser, pasaj, kelime)
        reports/derlem_dislananlar.csv  (eser_id, neden)
        reports/derlem_yinelenenler.csv (yinelenen/neredeyse yinelenen pasaj çiftleri)

Yinelenen pasaj politikası: aynı eser içindeki tekrarda sonraki kopya atılır; farklı eserler
arasındaki tekrarda İKİ kopya da atılır (hangisinin asıl olduğu belirsiz ve gruplu doğrulamada
iki tarafa düşebilir).
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from .metadata import exclusion_reasons, load_authors, load_works
from .normalize import split_paragraphs
from .paths import DATA_DIR, REPORTS_DIR, processed_path
from .segment import DEFAULT_MIN_WORDS, find_duplicates, make_passages, word_count

CORPUS_COLUMNS = ("pasaj_id", "eser_id", "yazar", "eser", "yıl", "dönem", "tür", "kaynak_url", "paragraf")
DEFAULT_GENRES = ("roman", "hikâye")
MIN_AUTHORS_PER_PERIOD = 3


@dataclass
class BuildResult:
    rows: list[dict[str, str]]
    open_works: set[str]
    excluded: list[tuple[str, str]]
    duplicates: list[dict[str, str]]
    warnings: list[str]


def build(data_dir: Path, on: date, genres: tuple[str, ...], min_words: int) -> BuildResult:
    authors = load_authors(data_dir / "authors.csv")
    works = load_works(data_dir / "works.csv", authors)
    rows: list[dict[str, str]] = []
    excluded: list[tuple[str, str]] = []
    open_works = {w.eser_id for w in works.values() if w.paylasim == "açık"}

    for w in works.values():
        a = authors[w.yazar_id]
        reasons = exclusion_reasons(w, a, on, genres)
        processed = processed_path(data_dir, w)
        if not processed.exists():
            reasons.append("işlenmiş metin yok (sources fetch/prepare çalıştırılmadı)")
        if reasons:
            excluded.extend((w.eser_id, r) for r in reasons)
            continue
        passages = make_passages(split_paragraphs(processed.read_text(encoding="utf-8").strip()), min_words)
        if not passages:
            excluded.append((w.eser_id, f"eser {min_words} kelimeden kısa"))
            continue
        for i, p in enumerate(passages, start=1):
            rows.append({
                "pasaj_id": f"{w.eser_id}-{i:04d}", "eser_id": w.eser_id, "yazar": a.yazar, "eser": w.eser,
                "yıl": "" if w.yil is None else str(w.yil), "dönem": a.donem, "tür": w.tur,
                "kaynak_url": w.kaynak_url, "paragraf": p,
            })

    # Yinelenenler
    drop: set[int] = set()
    duplicates = []
    for i, j, score in find_duplicates([r["paragraf"] for r in rows]):
        ri, rj = rows[i], rows[j]
        same_work = ri["eser_id"] == rj["eser_id"]
        drop.add(j)
        if not same_work:
            drop.add(i)
        duplicates.append({"pasaj_1": ri["pasaj_id"], "pasaj_2": rj["pasaj_id"], "skor": str(score),
                           "işlem": "ikincisi atıldı" if same_work else "ikisi de atıldı (farklı eserler)"})
    rows = [r for k, r in enumerate(rows) if k not in drop]

    warnings = []
    authors_per_period: dict[str, set[str]] = defaultdict(set)
    for r in rows:
        authors_per_period[r["dönem"]].add(r["yazar"])
    for period, names in sorted(authors_per_period.items()):
        if len(names) < MIN_AUTHORS_PER_PERIOD:
            warnings.append(f"{period}: yalnız {len(names)} yazar; yazara göre gruplu değerlendirme "
                            f"için en az {MIN_AUTHORS_PER_PERIOD} gerekli")
    return BuildResult(rows, open_works, excluded, duplicates, warnings)


def _write_csv(path: Path, columns: tuple[str, ...], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def summary_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    works: dict[tuple[str, str], set[str]] = defaultdict(set)
    passages: Counter = Counter()
    words: Counter = Counter()
    for r in rows:
        key = (r["dönem"], r["yazar"])
        works[key].add(r["eser_id"])
        passages[key] += 1
        words[key] += word_count(r["paragraf"])
    return [{"dönem": d, "yazar": y, "eser": str(len(works[(d, y)])), "pasaj": str(passages[(d, y)]),
             "kelime": str(words[(d, y)])} for d, y in sorted(works)]


def write_outputs(res: BuildResult, data_dir: Path, reports_dir: Path) -> None:
    _write_csv(data_dir / "yerel" / "corpus_tam.csv", CORPUS_COLUMNS, res.rows)
    _write_csv(data_dir / "corpus.csv", CORPUS_COLUMNS, [r for r in res.rows if r["eser_id"] in res.open_works])
    _write_csv(reports_dir / "derlem_ozeti.csv", ("dönem", "yazar", "eser", "pasaj", "kelime"),
               summary_rows(res.rows))
    _write_csv(reports_dir / "derlem_dislananlar.csv", ("eser_id", "neden"),
               [{"eser_id": e, "neden": n} for e, n in res.excluded])
    _write_csv(reports_dir / "derlem_yinelenenler.csv", ("pasaj_1", "pasaj_2", "skor", "işlem"), res.duplicates)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m uslup.corpus")
    ap.add_argument("komut", choices=("build",))
    ap.add_argument("--tarih", type=date.fromisoformat, default=date.today(),
                    help="kamu malı kontrolünün yapılacağı tarih (varsayılan: bugün)")
    ap.add_argument("--tur", nargs="+", default=list(DEFAULT_GENRES))
    ap.add_argument("--min-kelime", type=int, default=DEFAULT_MIN_WORDS)
    ap.add_argument("--data", type=Path, default=DATA_DIR)
    ap.add_argument("--reports", type=Path, default=REPORTS_DIR)
    args = ap.parse_args(argv)

    res = build(args.data, args.tarih, tuple(args.tur), args.min_kelime)
    write_outputs(res, args.data, args.reports)
    n_works = len({r["eser_id"] for r in res.rows})
    print(f"Derlem: {len(res.rows)} pasaj, {n_works} eser.  Dışlanan eser: "
          f"{len({e for e, _ in res.excluded})}.  Yinelenen çift: {len(res.duplicates)}.")
    for w in res.warnings:
        print("UYARI:", w, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
