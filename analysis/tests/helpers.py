"""Testler için küçük veri dizini üreticisi."""

from __future__ import annotations

import csv
from pathlib import Path

from uslup.metadata import AUTHOR_COLUMNS, WORK_COLUMNS


def author(yazar_id, **kw):
    row = {"yazar_id": yazar_id, "yazar": yazar_id.title(), "doğum": "1850", "ölüm": "1900",
           "ölüm_kaynağı": "test", "dönem": "Tanzimat", "dönem_onay": "evet", "not": ""}
    row.update(kw)
    return row


def work(eser_id, yazar_id, **kw):
    row = {"eser_id": eser_id, "yazar_id": yazar_id, "eser": eser_id.title(), "yıl": "1880", "tür": "roman",
           "kaynak": "elle", "kaynak_kimlik": "", "kaynak_url": f"https://example.org/{eser_id}",
           "edisyon": "test", "lisans": "kamu malı", "paylaşım": "açık", "sadeleştirilmiş": "hayır", "not": "",
           "dışla": ""}
    row.update(kw)
    return row


def write_csv(path: Path, columns, rows) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def make_data_dir(tmp: Path, authors, works, texts: dict[str, str]) -> Path:
    data = tmp / "data"
    (data / "processed").mkdir(parents=True, exist_ok=True)
    write_csv(data / "authors.csv", AUTHOR_COLUMNS, authors)
    write_csv(data / "works.csv", WORK_COLUMNS, works)
    sharing = {w["eser_id"]: w["paylaşım"] for w in works}
    for eser_id, text in texts.items():
        base = data / "yerel" if sharing.get(eser_id) == "yerel" else data
        (base / "processed").mkdir(parents=True, exist_ok=True)
        (base / "processed" / f"{eser_id}.txt").write_text(text, encoding="utf-8")
    return data


def paragraph(seed: str, n_words: int) -> str:
    """Birbirinden farklı, yinelenen sayılmayacak bir paragraf üretir."""
    return " ".join(f"{seed}{i}" for i in range(n_words)) + "."
