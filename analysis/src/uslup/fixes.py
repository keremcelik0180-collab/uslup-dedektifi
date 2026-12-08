"""Esere özgü, belgelenmiş metin düzeltmeleri (`data/duzeltmeler.csv`).

Ham dosyalar elle düzenlenmez; bir baskının dizgi/OCR kusurları burada kural olarak yazılır ve
`prepare` sırasında normalize edilmiş metne uygulanır. Her kuralın gerekçesi dosyadadır ve kaç kez
uygulandığı raporlanır.

Kural türleri:
- `regex`: `desen` → `yerine` (Python `re.sub`).
- `ocr_bitisik`: OCR'ın böldüğü kelimeyi birleştirir ("Ye niköy" → "Yeniköy"). `desen` sol parçanın
  kalıbıdır (ör. büyük harf + en çok 1 küçük harf). Sol + sağ parça **aynı metinde bölünmeden de
  geçiyorsa** birleştirilir; geçmiyorsa gerçek iki kelime sayılır ("Ya bu" kalır, "Yabu" yok).
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

FIX_COLUMNS = ("eser_id", "tür", "desen", "yerine", "gerekçe")
FIX_TYPES = ("regex", "ocr_bitisik")
_WORD = re.compile(r"\w+")
_LOWER_PART = r"[a-zçğıöşüâîû]+"


@dataclass(frozen=True)
class Fix:
    eser_id: str
    tur: str
    desen: str
    yerine: str
    gerekce: str


def load_fixes(path: Path) -> list[Fix]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if tuple(reader.fieldnames or ()) != FIX_COLUMNS:
            raise ValueError(f"{path.name}: başlık {FIX_COLUMNS} olmalı")
        fixes = []
        for row in reader:
            if row["tür"] not in FIX_TYPES:
                raise ValueError(f"{path.name}: bilinmeyen tür {row['tür']!r}")
            if not row["gerekçe"].strip():
                raise ValueError(f"{path.name}: {row['eser_id']} kuralının gerekçesi yok")
            re.compile(row["desen"])
            fixes.append(Fix(row["eser_id"], row["tür"], row["desen"], row["yerine"], row["gerekçe"]))
    return fixes


def _join_ocr_splits(text: str, left: str) -> tuple[str, int]:
    pattern = re.compile(rf"\b({left}) ({_LOWER_PART})\b")
    # Birleşik biçim metinde bölünmeden geçiyorsa (bölünmüş hâli boşluk içerdiği için sayılmaz) kanıttır.
    words = Counter(_WORD.findall(text))
    count = 0

    def repl(m: re.Match[str]) -> str:
        nonlocal count
        joined = m.group(1) + m.group(2)
        if words[joined] or words[joined.lower()]:
            count += 1
            return joined
        return m.group(0)

    return pattern.sub(repl, text), count


def apply_fixes(text: str, fixes: list[Fix], eser_id: str) -> tuple[str, list[tuple[Fix, int]]]:
    """Esere ait kuralları sırayla uygular; (metin, [(kural, uygulama sayısı)]) döndürür."""
    applied = []
    for fx in fixes:
        if fx.eser_id != eser_id:
            continue
        if fx.tur == "regex":
            text, n = re.subn(fx.desen, fx.yerine, text)
        else:
            text, n = _join_ocr_splits(text, fx.desen)
        applied.append((fx, n))
    return text, applied
