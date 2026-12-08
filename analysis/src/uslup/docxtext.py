"""Word (.docx) çevrimyazılarından düz metin (kaynak türü `docx`).

- Yalnız `word/document.xml` gövde paragrafları okunur (dipnot/yorum alınmaz); harici kütüphane yok.
- `kaynak_kimlik` hangi paragraflardan başlanacağını söyler: `p3-` → 3. paragraftan sona (başlık ve
  açıklama satırlarını atlamak için), `p3-200` → 3..200.
- Çevirmenin işaretleri: `[?]` (belirsiz okuma) ve `[okunamadı]` silinir; kelime içi tamamlamalar
  (`olunca[ya]`, `mühey[yâ]`) köşeli ayraçsız birleştirilir. Aksi hâlde `?` soru işareti sayımını şişirir.
- Kitap sayfası işaretleri `[s. 18]` silinir. Sayfa sınırı bir paragrafı bölmüşse (önceki paragraf cümle
  sonu işaretiyle bitmiyor, yeni parça diyalog çizgisiyle başlamıyor) iki parça birleştirilir.
"""

from __future__ import annotations

import re
import zipfile
from html import unescape
from pathlib import Path

_PARA = re.compile(r"<w:p[ >].*?</w:p>|<w:p/>", re.S)
_TEXT = re.compile(r"<w:t(?: [^>]*)?>(.*?)</w:t>|<w:(tab|br)\b[^>]*/>", re.S)
_PAGE_MARK = re.compile(r"\[s\.\s*\d+\]\s*")
_PARA_SPEC = re.compile(r"p(\d+)-(\d*)")
_SENTENCE_END = tuple(".!?…:;\"”»)")
_UNCERTAIN = re.compile(r"\s*\[(?:\?|okunamadı)\]")
_COMPLETION = re.compile(r"\[([^\]\s?]{1,4})\]")


def clean_editorial_marks(text: str) -> str:
    return _COMPLETION.sub(r"\1", _UNCERTAIN.sub("", text))


def parse_para_spec(spec: str) -> tuple[int, int | None]:
    m = _PARA_SPEC.fullmatch(spec.strip())
    if not m:
        raise ValueError(f"docx paragraf aralığı anlaşılamadı: {spec!r} (ör. p3- ya da p3-200)")
    return int(m.group(1)), (int(m.group(2)) if m.group(2) else None)


def docx_paragraphs(path: Path) -> list[str]:
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    out = []
    for p in _PARA.findall(xml):
        parts = []
        for text, tag in _TEXT.findall(p):
            parts.append(unescape(text) if not tag else (" " if tag == "tab" else "\n"))
        out.append("".join(parts))
    return out


def join_page_breaks(paragraphs: list[str]) -> list[str]:
    out: list[str] = []
    for p in paragraphs:
        marked = bool(_PAGE_MARK.match(p.lstrip()))
        p = _PAGE_MARK.sub("", p).strip()
        if not p:
            continue
        if (marked and out and not out[-1].endswith(_SENTENCE_END)
                and not p.startswith(("—", "-", "–"))):
            out[-1] = f"{out[-1]} {p}"
        else:
            out.append(p)
    return out


def docx_to_text(path: Path, spec: str) -> str:
    start, end = parse_para_spec(spec)
    paras = [p for p in docx_paragraphs(path) if p.strip()]
    paras = [clean_editorial_marks(p) for p in paras[start - 1:end]]
    return "\n\n".join(join_page_breaks(paras))
