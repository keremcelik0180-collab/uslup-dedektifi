"""Pasaj bölme ve yinelenen pasaj tespiti.

Pasaj: aynı eser içindeki ardışık paragrafların en az `min_words` kelimeye ulaşana kadar
birleştirilmesi. Kısa diyalog satırları tek başına örnek olmaz; pasaj asla iki eseri karıştırmaz
(fonksiyon tek bir eserin paragraflarını alır).
"""

from __future__ import annotations

import hashlib
import re
from collections import defaultdict
from itertools import combinations

# Kesme işaretli çekim ekleri kelimeye dahildir: "İstanbul'a" tek kelime.
_WORD = re.compile(r"\w+(?:'\w+)*")

DEFAULT_MIN_WORDS = 60


def word_count(text: str) -> int:
    return len(_WORD.findall(text))


def make_passages(paragraphs: list[str], min_words: int = DEFAULT_MIN_WORDS) -> list[str]:
    """Paragrafları sırayla birleştirerek >= min_words kelimelik pasajlar üretir.

    Sondaki eşik altı artık bir önceki pasaja eklenir; eserin tamamı eşiğin altındaysa
    hiç pasaj üretilmez.
    """
    passages: list[str] = []
    buf: list[str] = []
    n = 0
    for p in paragraphs:
        buf.append(p)
        n += word_count(p)
        if n >= min_words:
            passages.append("\n".join(buf))
            buf, n = [], 0
    if buf and passages:
        passages[-1] = passages[-1] + "\n" + "\n".join(buf)
    return passages


# --- Yinelenen tespiti -------------------------------------------------------

_SHINGLE = 5          # kelime 5-gramları
_SAMPLE_MOD = 4       # aday üretimi için shingle'ların ~1/4'ü örneklenir
NEAR_DUP_JACCARD = 0.8


def _canon_words(text: str) -> list[str]:
    return _WORD.findall(text.casefold())


def _shingles(words: list[str]) -> set[str]:
    if len(words) < _SHINGLE:
        return {" ".join(words)} if words else set()
    return {" ".join(words[i:i + _SHINGLE]) for i in range(len(words) - _SHINGLE + 1)}


def _h(s: str) -> int:
    return int.from_bytes(hashlib.blake2b(s.encode("utf-8"), digest_size=8).digest(), "big")


def find_duplicates(texts: list[str], threshold: float = NEAR_DUP_JACCARD) -> list[tuple[int, int, float]]:
    """(i, j, skor) çiftleri, i < j. Skor = max(Jaccard, kapsama); birebir aynılar 1.0.

    Büyük derlemde O(n²) karşılaştırmadan kaçınmak için örneklenmiş shingle'lar üzerinden
    aday çiftler bulunur, sonra gerçek Jaccard hesaplanır.
    """
    sh = [_shingles(_canon_words(t)) for t in texts]
    index: dict[int, list[int]] = defaultdict(list)
    for i, s in enumerate(sh):
        for x in s:
            hx = _h(x)
            if hx % _SAMPLE_MOD == 0:
                index[hx].append(i)
    shared: dict[tuple[int, int], int] = defaultdict(int)
    for ids in index.values():
        if len(ids) > 200:  # çok yaygın kalıp ("dedi ki ..."), aday üretmez
            continue
        for a, b in combinations(sorted(set(ids)), 2):
            shared[(a, b)] += 1
    # Örneklemede hiç ortak shingle düşmeyen kısa metinler için birebir eşleşmeyi ayrıca yakala.
    exact: dict[str, list[int]] = defaultdict(list)
    for i, t in enumerate(texts):
        exact[" ".join(_canon_words(t))].append(i)
    for ids in exact.values():
        for a, b in combinations(ids, 2):
            shared[(a, b)] += 1_000_000

    out = []
    for (a, b) in shared:
        sa, sb = sh[a], sh[b]
        if not sa or not sb:
            continue
        inter = len(sa & sb)
        # Jaccard: neredeyse aynı pasaj. Kapsama: kısa pasaj uzunun içinde (antoloji alıntısı).
        score = max(inter / len(sa | sb), inter / min(len(sa), len(sb)))
        if score >= threshold:
            out.append((a, b, round(score, 4)))
    return sorted(out)
