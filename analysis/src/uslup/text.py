"""Türkçe metin kuralları — `shared/spec/metin_kurallari.md` uygulaması (TS karşılığı: web/src/lib/text.ts)."""

from __future__ import annotations

from .normalize import strip_circumflex

__all__ = ["is_letter", "tr_lower", "words", "letter_count", "sentences", "ABBREVIATIONS", "strip_circumflex"]

ABBREVIATIONS = frozenset("Dr Prof Doç Av Yrd Bkz bkz vs vb No s S M Mme Mlle Mr".split())
_SENT_END = ".!?…"
_SENT_CLOSE = "\"')"
_JOINERS = "'-"


def is_letter(c: str) -> bool:
    # str.isalpha = Unicode L* kategorileri (tüm kod noktalarında denetlendi), category() çağrısından çok hızlı
    return c.isalpha()


def tr_lower(s: str) -> str:
    s = s.replace("I", "ı").replace("İ", "i")
    out = []
    for c in s:
        low = c.lower()
        out.append(low if len(low) == 1 else c)
    return "".join(out)


def words(text: str) -> list[str]:
    """Spesifikasyon §4: harf dizileri; iki yanı harf olan tek ' ya da - kelimeyi bölmez."""
    result: list[str] = []
    n = len(text)
    i = 0
    while i < n:
        if not is_letter(text[i]):
            i += 1
            continue
        j = i
        while j < n:
            if is_letter(text[j]):
                j += 1
            elif text[j] in _JOINERS and j + 1 < n and is_letter(text[j + 1]) and j > i:
                j += 1
            else:
                break
        result.append(text[i:j])
        i = j
    return result


def letter_count(word: str) -> int:
    return sum(1 for c in word if is_letter(c))


def _last_word(s: str) -> str:
    w = words(s)
    return w[-1] if w else ""


def sentences(text: str) -> list[str]:
    """Spesifikasyon §6. Kelime içermeyen parçalar atılır."""
    result: list[str] = []
    for para in text.split("\n\n"):
        start = 0
        i = 0
        n = len(para)
        while i < n:
            if para[i] in _SENT_END:
                j = i
                while j < n and para[j] in _SENT_END:
                    j += 1
                while j < n and para[j] in _SENT_CLOSE:
                    j += 1
                at_break = j == n or para[j].isspace()
                abbrev = para[i:j] == "." and _last_word(para[start:i]) in ABBREVIATIONS \
                    and not para[start:i].endswith(" ")
                if at_break and not abbrev:
                    result.append(para[start:j].strip())
                    start = j
                i = j
            else:
                i += 1
        result.append(para[start:].strip())
    return [s for s in result if words(s)]
