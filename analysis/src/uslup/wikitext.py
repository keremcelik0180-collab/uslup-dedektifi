"""Vikikaynak wikitext'ini düz metne çevirir.

Düzyazı gövdesi dışındaki her şey atılır: şablonlar ({{...}}), dipnotlar (<ref>), şiir blokları
(<poem>), tablolar, başlıklar, kategori/dosya bağlantıları, yorumlar. Bağlantıların yalnız görünen
metni kalır. Paragraf yapısı (boş satırlar) korunur.
"""

from __future__ import annotations

import html
import re

_COMMENT = re.compile(r"<!--.*?-->", re.S)
_REF = re.compile(r"<ref[^>/]*/>|<ref[^>]*>.*?</ref>", re.S | re.I)
_POEM = re.compile(r"<poem[^>]*>.*?</poem>", re.S | re.I)
_NOINCLUDE = re.compile(r"<noinclude>.*?</noinclude>", re.S | re.I)
_TAG = re.compile(r"</?[a-zA-Z][^>]*>")
_TABLE = re.compile(r"^\{\|.*?^\|\}", re.S | re.M)
_HEADING = re.compile(r"^=+[^=\n].*?=+\s*$", re.M)
_MAGIC = re.compile(r"__[A-ZÇĞİÖŞÜ]+__")
_FILE_CAT = re.compile(r"\[\[(?:Kategori|Category|Dosya|File|Resim|Image):[^\[\]]*(?:\[\[[^\]]*\]\][^\[\]]*)*\]\]", re.I)
_WIKILINK = re.compile(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]")
_EXTLINK = re.compile(r"\[(?:https?:)?//\S+\s+([^\]]*)\]")
_BARE_EXTLINK = re.compile(r"\[(?:https?:)?//\S+\]")
_BOLD_ITALIC = re.compile(r"'{2,}")
_LIST_MARK = re.compile(r"^[*#:;]+\s*", re.M)
_HR = re.compile(r"^-{4,}\s*$", re.M)


def _strip_templates(text: str) -> str:
    """İç içe {{...}} şablonlarını siler."""
    out = []
    depth = 0
    i = 0
    while i < len(text):
        if text.startswith("{{", i):
            depth += 1
            i += 2
        elif text.startswith("}}", i) and depth:
            depth -= 1
            i += 2
        else:
            if depth == 0:
                out.append(text[i])
            i += 1
    return "".join(out)


def wikitext_to_text(wt: str) -> str:
    t = _COMMENT.sub("", wt)
    t = _NOINCLUDE.sub("", t)
    t = _REF.sub("", t)
    t = _POEM.sub("\n\n", t)
    t = _strip_templates(t)
    t = _TABLE.sub("", t)
    t = _HEADING.sub("\n", t)
    t = _MAGIC.sub("", t)
    t = _FILE_CAT.sub("", t)
    t = _WIKILINK.sub(r"\1", t)
    t = _EXTLINK.sub(r"\1", t)
    t = _BARE_EXTLINK.sub("", t)
    t = re.sub(r"<br\s*/?>", "\n", t, flags=re.I)
    t = _TAG.sub("", t)
    t = _BOLD_ITALIC.sub("", t)
    t = _LIST_MARK.sub("", t)
    t = _HR.sub("\n", t)
    return html.unescape(t)
