"""Metin normalizasyonu: kaynaklar arası yazım farklarını (tırnak, tire, boşluk, Unicode biçimi)
tek bir biçime indirir. Amaç, modelin dönemi değil yayıncının dizgi alışkanlığını öğrenmesini önlemek.

Kurallar (Python ve ileride TS aynı sırayla uygular):
1. Unicode NFC (birleşik "a + ̂" → "â").
2. Görünmez karakterler silinir: yumuşak tire, sıfır genişlikli boşluk/birleştirici, BOM.
3. Bölünmez ve diğer Unicode boşluklar → normal boşluk.
4. Tırnaklar: “ ” „ « » ″ → "   ·   ‘ ’ ‚ ′ ` → '
5. Tireler: – — ― (ve iki kısa çizgi "--") → —
   Boşluklar arasındaki ya da satır başında boşluktan önce gelen kısa çizgi de diyalog/ara söz
   tiresidir → —  ("- Evet", "valide - kırk"). Paragraf başında harfe yapışık kısa çizgi de
   diyalog tiresidir ("-Gelmedi." → "— Gelmedi."). Kelime içi kısa çizgi kalır ("ziya-yı").
6. Üç nokta: "..." ve daha uzun nokta dizileri → …
7. Satır sonları \\n; tek satır sonları boşluk olur, boş satır paragraf ayırır.
8. Noktalamadan önceki boşluk silinir ("dedi ki :" → "dedi ki:"); bazı baskıların Fransız
   dizgi alışkanlığıdır, üslup değil.
9. Satır içi ardışık boşluklar teke iner; paragraf başı/sonu kırpılır.

Şapkalı harfler (â î û) KORUNUR. Kaynaklar şapkayı tutarsız kullandığı için `strip_circumflex`
ile şapkasız bir görünüm de üretilebilir (Risk R2).
"""

from __future__ import annotations

import re
import unicodedata

_INVISIBLE = dict.fromkeys(map(ord, "­​‌‍⁠﻿"), None)
_SPACES = re.compile(r"[   -   　\t]")
_DQUOTES = str.maketrans({c: '"' for c in "“”„«»″"})
_SQUOTES = str.maketrans({c: "'" for c in "‘’‚′`"})
_DASHES = re.compile(r"[–—―]|(?<!-)--(?!-)")
_SPACED_HYPHEN = re.compile(r"(?:(?<=\s)|^)-(?=\s)", re.M)
_LEADING_HYPHEN = re.compile(r"^-(?=[^\W\d_])")  # paragraf başında boşluksuz diyalog tiresi: "-Gelmedi."
_DOTS = re.compile(r"\.{3,}")
_SPACE_BEFORE_PUNCT = re.compile(r" +(?=[,.;:!?…])")
_MULTISPACE = re.compile(r" {2,}")
_PARA_SPLIT = re.compile(r"\n\s*\n")

_CIRCUMFLEX = str.maketrans("âîûÂÎÛ", "aiuAIU")


def normalize_text(text: str) -> str:
    """Ham metni normalize eder; paragraflar tek bir boş satırla ayrılır."""
    text = unicodedata.normalize("NFC", text)
    text = text.translate(_INVISIBLE)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = _SPACES.sub(" ", text)
    text = text.translate(_DQUOTES).translate(_SQUOTES)
    text = _DASHES.sub("—", text)
    text = _DOTS.sub("…", text)
    paragraphs = []
    for block in _PARA_SPLIT.split(text):
        p = " ".join(line.strip() for line in block.split("\n"))
        p = _MULTISPACE.sub(" ", p).strip()
        p = _SPACED_HYPHEN.sub("—", p)
        p = _LEADING_HYPHEN.sub("— ", p)
        p = _SPACE_BEFORE_PUNCT.sub("", p)
        if p:
            paragraphs.append(p)
    return "\n\n".join(paragraphs)


def split_paragraphs(normalized: str) -> list[str]:
    return [p for p in normalized.split("\n\n") if p]


def strip_circumflex(text: str) -> str:
    """â→a, î→i, û→u. Yalnız karşılaştırma/ablation için; derlem metni değişmez."""
    return text.translate(_CIRCUMFLEX)
