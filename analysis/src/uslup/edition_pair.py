"""Faz B-3 şişirme kontrolü — aynı metnin iki baskısı (saf edisyon etkisi).

Aynı yazar, aynı eser, aynı sayfalar; tek fark baskı. Bu yüzden iki baskı arasındaki özellik ve tahmin farkı
doğrudan edisyonun etkisidir. Şu an: Eylül — Can (tanıtım PDF'i, ilk 7 sayfa) ↔ TDK 2024 (1901 ilk baskı esas).

1. **Hizalama:** iki metin kelime düzeyinde (`difflib`, küçük harf + şapkasız + noktalamasız anahtar) hizalanır;
   eşleşmeyen kelime grupları (değiştirilen / eklenen / silinen) sayılır ve örneklenir.
2. **Eşli pasajlar:** A baskısı derlemdeki gibi ≥ 60 kelimelik pasajlara bölünür; her pasajın kelime aralığı
   hizalamayla B'ye taşınır. Böylece her pasajın iki baskıdaki hâli yan yana durur.
3. **Özellik farkı:** her özellik için eşli fark ortalaması; derlemdeki pasajlar arası standart sapmaya bölünerek
   (etki büyüklüğü) "bu baskı farkı, pasajlar arası olağan farkın ne kadarı?" sorusuna cevap verir.
4. **Tahmin farkı:** ana dönem modeli (`evaluate.feature_model`) eserin yazarı **hariç** tüm yazarlarla
   eğitilir (köken sözlüğü de yalnız onların eserlerinden); iki baskının pasajları için dönem tahmini ve tahminlerin uyuşma oranı raporlanır.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from difflib import SequenceMatcher

import pandas as pd

from .features import extract
from .normalize import normalize_text, split_paragraphs, strip_circumflex
from .segment import DEFAULT_MIN_WORDS, make_passages
from .text import tr_lower

_TOKEN = re.compile(r"\S+")
_NON_LETTER = re.compile(r"[^\w]|_|\d")


@dataclass
class Token:
    start: int
    end: int
    key: str


def tokenize(text: str) -> list[Token]:
    """Boşlukla ayrılmış parçalar; anahtar = küçük harf, şapkasız, yalnız harfler. Harfsiz parçalar atlanır."""
    out = []
    for m in _TOKEN.finditer(text):
        k = _NON_LETTER.sub("", strip_circumflex(tr_lower(m.group())))
        if k:
            out.append(Token(m.start(), m.end(), k))
    return out


@dataclass
class Alignment:
    a: list[Token]
    b: list[Token]
    a_to_b: dict[int, int]                 # eşleşen A kelimesi → B kelimesi
    changes: list[tuple[str, str, str]]    # (tür, A parçası, B parçası); tür: değişti / A'da yok / B'de yok
    b_start: int                           # B'de hizalanan bölgenin ilk / son+1 kelimesi
    b_end: int


def align(a_text: str, b_text: str, b_window: float = 3.0) -> Alignment:
    """A'yı B'nin başında hizalar. B uzun olabilir (tam roman): yalnız ilk `b_window` × len(A) kelimesine bakılır."""
    a, b = tokenize(a_text), tokenize(b_text)
    b = b[: max(1, int(b_window * len(a)))]
    sm = SequenceMatcher(None, [t.key for t in a], [t.key for t in b], autojunk=False)
    a_to_b: dict[int, int] = {}
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            a_to_b[blk.a + k] = blk.b + k
    if not a_to_b:
        raise ValueError("iki metin hizalanamadı")
    b_start, b_end = min(a_to_b.values()), max(a_to_b.values()) + 1
    changes = []
    names = {"replace": "değişti", "delete": "B'de yok", "insert": "A'da yok"}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal" or j2 <= b_start or j1 >= b_end:   # hizalanan bölgenin dışındaki B kuyruğu sayılmaz
            continue
        changes.append((names[tag], a_text[a[i1].start:a[i2 - 1].end] if i2 > i1 else "",
                        b_text[b[j1].start:b[j2 - 1].end] if j2 > j1 else ""))
    return Alignment(a, b, a_to_b, changes, b_start, b_end)


def _map_index(al: Alignment, i: int) -> int:
    """A kelime indeksini B'ye: i'den sonraki ilk eşleşen kelimenin karşılığı (yoksa hizalanan bölgenin sonu)."""
    for k in range(i, len(al.a)):
        if k in al.a_to_b:
            return al.a_to_b[k]
    return al.b_end


def paired_passages(a_text: str, b_text: str, al: Alignment,
                    min_words: int = DEFAULT_MIN_WORDS) -> list[tuple[str, str]]:
    """A'nın derlem usulü pasajları ve B'deki karşılıkları."""
    passages = make_passages(split_paragraphs(a_text), min_words)
    out, pos = [], 0
    for p in passages:
        n = len(tokenize(p))
        i, j = pos, pos + n
        pos = j
        bi = _map_index(al, i)
        bj = _map_index(al, j) if j < len(al.a) else al.b_end
        if bj <= bi:
            continue
        b_part = b_text[al.b[bi].start:al.b[bj - 1].end]
        out.append((p, b_part))
    return out


def pair_features(pairs: list[tuple[str, str]], lexicon: dict[str, str]) -> tuple[pd.DataFrame, pd.DataFrame]:
    return (pd.DataFrame([extract(a, lexicon=lexicon) for a, _ in pairs]),
            pd.DataFrame([extract(b, lexicon=lexicon) for _, b in pairs]))


def feature_differences(fa: pd.DataFrame, fb: pd.DataFrame, corpus_sd: pd.Series,
                        a_name: str, b_name: str) -> pd.DataFrame:
    diff = fb - fa
    out = pd.DataFrame({a_name: fa.mean(), b_name: fb.mean(), "fark": diff.mean()})
    out["etki"] = out["fark"] / corpus_sd.reindex(out.index).replace(0, float("nan"))
    out["mutlak_etki"] = out["etki"].abs()
    return out.sort_values("mutlak_etki", ascending=False)


def load_pair(a_path, b_path) -> tuple[str, str]:
    return (normalize_text(a_path.read_text(encoding="utf-8")),
            normalize_text(b_path.read_text(encoding="utf-8")))
