"""Kitap PDF'lerinden çıkarılan sayfa metinlerini düzyazıya çevirir.

pypdf her sayfayı satır satır verir; bu modül yalnız bu satırlarla çalışır, böylece PDF olmadan
test edilebilir. Uygulanan kurallar, sırasıyla:

1. Sayfa başlığı: ilk satır yalnız sayfa numarasıysa ya da "•" ile numara içeriyorsa atılır
   ("28 • AHMED MIDHAT EFENDI", "FELÂTUN BEY ILE RÂKIM EFENDI • 33", "26"; TDK: "18 | Eylül"); YKY düzeninde numara +
   kısa başlık ("134 Otlakçı", "Düğün Dönüşü 135"). Ardından gelen kısa, noktalamasız hikâye adı da atılır.
2. Bölüm başlığı: tamamı büyük harf kısa satırlar (≤ 6 kelime) atılır ("BİRİNCİ BÂB"). Böyle bir
   başlık sayfanın ilk 5 satırı içindeyse, ondan önceki kısa satırlar da (kitap adı, alt başlık) atılır.
3. Dipnotlar: metinde kelimeye/noktalamaya yapışık dipnot numaraları bulunur ("berkemâl73",
   "sordu4:", "[50]"). Sayfanın alt yarısında bu numaraların en küçüğüyle başlayan satırdan
   itibaren her şey dipnottur ve atılır; numaralar da metinden silinir.
4. Satır sonu hecelemesi: "ev-" + "velce" → "evvelce". Farsça izafet tiresi korunur
   ("ziya-" + "yı şems" → "ziya-yı şems"). Yumuşak tire (U+00AD) ile biten satır her zaman birleşir.
5. Paragraf: terminal noktalamayla biten ve sayfadaki tipik satırdan belirgin kısa olan satır
   paragrafı bitirir. Sayfa geçişinde cümle bölünmüşse paragraf sürer.
"""

from __future__ import annotations

import re
import statistics

# "273/312" (e-kitap dönüşümü) sayfa/toplam. OCR'lı baskılarda sayfa numarasındaki rakamlar harf olarak okunabilir: "lO" (10), "1 O" (10).
_PAGE_NUM = re.compile(r"^\s*(?:\d{1,4}\s*/\s*\d{1,4}|\d{1,4}|[lIı1]\s?[\dO]|\d\s?O)\s*$")
_RUNNING_HEAD = re.compile(r"(^\s*\d{1,4}\s*[•|])|([•|]\s*\d{1,4}\s*$)")  # TDK: "18 | Eylül", "Mehmet Rauf | 19"
# YKY düzeni: "134 Otlakçı", "1 O Otlakçı", "Düğün Dönüşü 135" — numara + kısa, noktalamasız başlık.
_SIDE_HEAD = re.compile(
    r"^\s*\d(?:\s?[\dO]){0,2}\s+[^\W\d_][^.!?…:;,\"“”]{0,38}$|^\s*[^\W\d_][^.!?…:;,\"“”]{0,38}\s\d{1,3}\s*$"
)
# Harfleri aralıklı dizilmiş büyük harf başlık, yanında sayfa no olabilir: "6 Ç A L I K U Ş U".
_SPACED_CAPS_HEAD = re.compile(r"^\s*(?:\d{1,4}\s+)?(?:[^\W\d_a-zçğıöşüâîû]\s+){3,}[^\W\d_a-zçğıöşüâîû](?:\s+\d{1,4})?\s*$")
_SOFT_HYPHEN = "­"
# Harfe ya da noktalamaya yapışık 1–4 haneli sayı (TDK baskısında dipnotlar 3.500'ü aşar). Noktalamadan önce rakam varsa ("19.00") dipnot değildir.
_MARKER = re.compile(
    r"(?:(?<=[^\W\d_])|(?<=[.,;:!?’'”\")\]…])(?<!\d[.,;:!?’'”\")\]…]))(\d{1,4})(?=[\s\-.,;:!?’'”\")…]|$)"
)
_BRACKET_MARKER = re.compile(r"\[(\d{1,3})\]")
_FOOTNOTE_START = re.compile(r"^\s*(\d{1,4})[.\s­]")
_IZAFET_TAIL = re.compile(r"^(y?[ıiuü])\b")
_TERMINAL = ("." , "!", "?", "…", ":", "\"", "”", "»")
_UPPER_LETTERS = re.compile(r"[^\W\d_]")


def _is_heading(line: str) -> bool:
    s = line.strip()
    letters = _UPPER_LETTERS.findall(s)
    return bool(letters) and len(s.split()) <= 6 and all(c == c.upper() for c in letters) and len(letters) >= 3


def _is_side_head(line: str) -> bool:
    return bool(_SIDE_HEAD.match(line)) and len(line.split()) <= 7


def _strip_running_head(lines: list[str]) -> list[str]:
    while lines and (not lines[0].strip() or _PAGE_NUM.match(lines[0]) or _RUNNING_HEAD.search(lines[0])
                     or _is_side_head(lines[0]) or _SPACED_CAPS_HEAD.match(lines[0])):
        lines = lines[1:]
    return lines


_NON_TITLE_CHAR = re.compile(r"[^\w\s'’]")


def _strip_title_lines(lines: list[str]) -> list[str]:
    """Sayfa başındaki hikâye/bölüm adı gibi kısa, noktalamasız satırları atar ("Gençlik", "Birinci Kısım").

    Gövde satırları sayfa genişliğindedir; kısa satır ancak paragraf sonudur ve noktalamayla biter.
    """
    if len(lines) < 3:
        return lines
    typical = statistics.median(len(x.strip()) for x in lines)
    for _ in range(2):
        s = lines[0].strip()
        if len(lines) > 1 and (_PAGE_NUM.match(s) or (
                len(s.split()) <= 5 and len(s) < 0.5 * typical and not _NON_TITLE_CHAR.search(s))):
            lines = lines[1:]
        else:
            break
    return lines


def _strip_headings(lines: list[str]) -> list[str]:
    for i, line in enumerate(lines[:5]):
        if _is_heading(line) and all(len(x.strip()) < 45 for x in lines[:i]):
            lines = lines[i + 1:]
            break
    return [x for x in lines if not _is_heading(x)]


def _markers(text: str) -> set[int]:
    nums = {int(m) for m in _MARKER.findall(text)}
    nums |= {int(m) for m in _BRACKET_MARKER.findall(text)}
    nums.discard(0)
    return nums


def _strip_footnotes(lines: list[str]) -> list[str]:
    markers = _markers("\n".join(lines))
    if not markers:
        return lines
    first = min(markers)
    half = len(lines) // 2

    def numbered(line: str) -> bool:
        m = _FOOTNOTE_START.match(line)
        return bool(m) and int(m.group(1)) in markers

    for i in range(2, len(lines)):
        m = _FOOTNOTE_START.match(lines[i])
        if not (m and int(m.group(1)) == first):
            continue
        # Alt yarıdaysa dipnottur; üst yarıda başlıyorsa (dipnotu bol sayfa) ardından en az 3 dipnot satırı gelmeli.
        if i >= half or sum(numbered(x) for x in lines[i + 1:]) >= 3:
            return lines[:i]
    return lines


def _remove_markers(line: str) -> str:
    line = _BRACKET_MARKER.sub("", line)
    return _MARKER.sub("", line)


def clean_page(text: str) -> list[str]:
    lines = [x.rstrip() for x in text.replace("\r", "").split("\n")]
    lines = _strip_running_head(lines)
    while lines and (not lines[-1].strip() or _PAGE_NUM.match(lines[-1])):  # alttaki sayfa/bölüm numarası
        lines = lines[:-1]
    # Dipnotlar başlıklardan önce: başlıktaki numara ("BİRİNCİ BÂB2") da dipnot bloğunun başını belirler.
    lines = _strip_footnotes(lines)
    lines = _strip_headings(lines)
    lines = _strip_title_lines([x for x in lines if x.strip()])
    return [_remove_markers(x) for x in lines]


def _join(prev: str, nxt: str) -> str:
    """Bir satırı sonrakine ekler; satır sonu hecelemesini çözer."""
    nxt = nxt.lstrip()
    if prev.endswith(_SOFT_HYPHEN):  # yalnız dizgi hecelemesi: her zaman birleşir
        return prev[:-1] + nxt
    if prev.endswith("-") and len(prev) > 1 and prev[-2].isalpha() and nxt[:1].islower():
        if _IZAFET_TAIL.match(nxt):
            return prev + nxt
        return prev[:-1] + nxt
    return prev + " " + nxt


def pages_to_text(pages: list[str]) -> str:
    """Sayfa metinlerini birleştirip paragrafları boş satırla ayrılmış düz metin döndürür."""
    paragraphs: list[str] = []
    current = ""
    for page in pages:
        lines = clean_page(page)
        if not lines:
            continue
        typical = statistics.median(len(x) for x in lines)
        for line in lines:
            current = _join(current, line) if current else line.strip()
            ends = line.rstrip().endswith(_TERMINAL)
            short = len(line.rstrip()) < 0.8 * typical
            if ends and short:
                paragraphs.append(current)
                current = ""
    if current:
        paragraphs.append(current)
    return "\n\n".join(paragraphs)


def parse_page_spec(spec: str) -> list[int]:
    """'s24-34' ya da 's3-5, s9' → 1 tabanlı sayfa numaraları."""
    pages: list[int] = []
    for part in spec.split(","):
        part = part.strip().removeprefix("s")
        if not part:
            continue
        if "-" in part:
            a, b = (int(x) for x in part.split("-"))
            pages.extend(range(a, b + 1))
        else:
            pages.append(int(part))
    return pages
