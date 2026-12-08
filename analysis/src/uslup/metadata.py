"""authors.csv ve works.csv şemaları, doğrulama ve derleme uygunluk kuralları.

İki tür sorun ayrı tutulur:
- Şema hatası (yanlış sütun, geçersiz değer, yinelenen kimlik): `SchemaError` fırlatılır, derleme durur.
- Uygunsuzluk (telifli, dönem onaysız, sadeleştirilmiş baskı...): eser derleme alınmaz ama
  gerekçesiyle raporlanır. Bu, "emin olmadığın etiketi kullanma" kuralının koddaki karşılığıdır.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from .copyright import is_public_domain, public_domain_from

PERIODS = ("Tanzimat", "Servet-i Fünun", "Fecr-i Âti", "Millî Edebiyat", "Erken Cumhuriyet")
APPROVAL_VALUES = ("evet", "hayır", "bekliyor")
GENRES = ("roman", "hikâye", "deneme", "makale", "gezi", "anı", "oyun", "mektup")
SIMPLIFIED_VALUES = ("evet", "hayır", "bilinmiyor")
SOURCES = ("vikikaynak", "elle", "pdf", "pdf_ocr", "docx")  # pdf_ocr: taranmış PDF, Tesseract (tur); docx: çevrimyazı
# açık: metin repoda yayımlanabilir. yerel: yalnız bu bilgisayarda (data/yerel/, git dışı) tutulur;
# eğitimde kullanılır ama metni repoya girmez (ör. yayınevinin "dijital ortamda yayımlanamaz" notu).
SHARING = ("açık", "yerel")

AUTHOR_COLUMNS = ("yazar_id", "yazar", "doğum", "ölüm", "ölüm_kaynağı", "dönem", "dönem_onay", "not")
WORK_COLUMNS = (
    "eser_id", "yazar_id", "eser", "yıl", "tür", "kaynak", "kaynak_kimlik",
    "kaynak_url", "edisyon", "lisans", "paylaşım", "sadeleştirilmiş", "not", "dışla",
)
# dışla: boş değilse eser derleme girmez; değer gerekçedir ve dışlama raporuna yazılır
# (ör. YZ çevrimyazısının hata oranı PLAN §4 sınırını aşıyor).
# ölüm_kaynağı bu değerdeyse ölüm yılı henüz doğrulanmamış sayılır.
UNVERIFIED = "doğrulanacak"


class SchemaError(ValueError):
    pass


@dataclass(frozen=True)
class Author:
    yazar_id: str
    yazar: str
    dogum: int | None
    olum: int | None
    olum_kaynagi: str
    donem: str
    donem_onay: str
    not_: str


@dataclass(frozen=True)
class Work:
    eser_id: str
    yazar_id: str
    eser: str
    yil: int | None
    tur: str
    kaynak: str
    kaynak_kimlik: str
    kaynak_url: str
    edisyon: str
    lisans: str
    paylasim: str
    sadelestirilmis: str
    not_: str
    disla: str = ""


def _read_rows(path: Path, expected: tuple[str, ...]) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        header = tuple(reader.fieldnames or ())
        if header != expected:
            raise SchemaError(f"{path.name}: sütunlar {header} olmalıydı: {expected}")
        return [{k: (v or "").strip() for k, v in row.items()} for row in reader]


def _opt_int(value: str, where: str) -> int | None:
    if value == "":
        return None
    try:
        return int(value)
    except ValueError:
        raise SchemaError(f"{where}: tam sayı bekleniyordu, '{value}' geldi") from None


def _check_choice(value: str, choices: tuple[str, ...], where: str, allow_empty: bool = False) -> None:
    if allow_empty and value == "":
        return
    if value not in choices:
        raise SchemaError(f"{where}: '{value}' geçersiz; izin verilenler: {', '.join(choices)}")


def load_authors(path: Path) -> dict[str, Author]:
    authors: dict[str, Author] = {}
    for i, r in enumerate(_read_rows(path, AUTHOR_COLUMNS), start=2):
        where = f"{path.name} satır {i}"
        if not r["yazar_id"]:
            raise SchemaError(f"{where}: yazar_id boş")
        if r["yazar_id"] in authors:
            raise SchemaError(f"{where}: yinelenen yazar_id '{r['yazar_id']}'")
        _check_choice(r["dönem"], PERIODS, where, allow_empty=True)
        _check_choice(r["dönem_onay"], APPROVAL_VALUES, where)
        if r["dönem_onay"] == "evet" and not r["dönem"]:
            raise SchemaError(f"{where}: dönem boşken dönem_onay 'evet' olamaz")
        authors[r["yazar_id"]] = Author(
            yazar_id=r["yazar_id"], yazar=r["yazar"],
            dogum=_opt_int(r["doğum"], where), olum=_opt_int(r["ölüm"], where),
            olum_kaynagi=r["ölüm_kaynağı"], donem=r["dönem"], donem_onay=r["dönem_onay"], not_=r["not"],
        )
    return authors


def load_works(path: Path, authors: dict[str, Author]) -> dict[str, Work]:
    works: dict[str, Work] = {}
    for i, r in enumerate(_read_rows(path, WORK_COLUMNS), start=2):
        where = f"{path.name} satır {i}"
        if not r["eser_id"]:
            raise SchemaError(f"{where}: eser_id boş")
        if r["eser_id"] in works:
            raise SchemaError(f"{where}: yinelenen eser_id '{r['eser_id']}'")
        if r["yazar_id"] not in authors:
            raise SchemaError(f"{where}: bilinmeyen yazar_id '{r['yazar_id']}'")
        _check_choice(r["tür"], GENRES, where)
        _check_choice(r["kaynak"], SOURCES, where)
        _check_choice(r["sadeleştirilmiş"], SIMPLIFIED_VALUES, where)
        _check_choice(r["paylaşım"], SHARING, where)
        if r["kaynak"] in ("pdf", "pdf_ocr", "docx") and r["paylaşım"] != "yerel":
            raise SchemaError(f"{where}: pdf/docx kaynaklı eser 'yerel' olmalı (yayınevi baskısı ya da kaynağı paylaşıma açık olmayan çevrimyazı)")
        works[r["eser_id"]] = Work(
            eser_id=r["eser_id"], yazar_id=r["yazar_id"], eser=r["eser"], yil=_opt_int(r["yıl"], where),
            tur=r["tür"], kaynak=r["kaynak"], kaynak_kimlik=r["kaynak_kimlik"], kaynak_url=r["kaynak_url"],
            edisyon=r["edisyon"], lisans=r["lisans"], paylasim=r["paylaşım"],
            sadelestirilmis=r["sadeleştirilmiş"], not_=r["not"], disla=r["dışla"],
        )
    return works


def exclusion_reasons(work: Work, author: Author, on: date, genres: tuple[str, ...]) -> list[str]:
    """Eser derleme alınamıyorsa nedenleri; boş liste = uygun."""
    reasons: list[str] = []
    if author.olum is None:
        reasons.append("yazarın ölüm yılı yok")
    elif not author.olum_kaynagi or author.olum_kaynagi == UNVERIFIED:
        reasons.append("ölüm yılının kaynağı doğrulanmamış")
    elif not is_public_domain(author.olum, on):
        reasons.append(f"telifli: {public_domain_from(author.olum)} yılında kamu malı olur")
    if not author.donem:
        reasons.append("yazarın dönemi belirlenmemiş")
    if author.donem_onay != "evet":
        reasons.append(f"dönem etiketi danışman onaylı değil ({author.donem_onay})")
    if work.sadelestirilmis != "hayır":
        reasons.append(f"sadeleştirilmiş baskı olabilir ({work.sadelestirilmis})")
    if not work.lisans:
        reasons.append("lisans bilgisi yok")
    if not work.kaynak_url:
        reasons.append("kaynak_url yok")
    if work.tur not in genres:
        reasons.append(f"tür kapsam dışı ({work.tur})")
    if work.disla:
        reasons.append(f"elle dışlandı: {work.disla}")
    return reasons
