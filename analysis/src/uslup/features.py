"""Pasaj özellikleri — `shared/spec/ozellikler.md` uygulaması (TS karşılığı: web/src/lib/features.ts).

    python -m uslup.features        # derlem_tam → data/yerel/ozellikler.csv
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from functools import cache, lru_cache
from pathlib import Path

from .paths import REPO_ROOT
from .text import letter_count, sentences, strip_circumflex, tr_lower, words

SHARED = REPO_ROOT / "shared"
MATTR_WINDOW = 50
LONG_WORD = 10
STEM_MIN = 4
STEM_MAX_SUFFIX = 6
_SOFTEN = {"p": "b", "ç": "c", "t": "d", "k": "ğ"}
_HARDEN = {v: k for k, v in _SOFTEN.items()}
_IZAFET_TAILS = frozenset({"ı", "i", "u", "ü", "yı", "yi", "yu", "yü"})
_AR_PATTERN = re.compile(r"(?:iyyet|iyet|iyat|ıyat|hane|perver|engiz|zade)[^\W\d_]{0,5}$")
_MEKTE = re.compile(r"m(?:ekte|akta|ekde|akda)(?![pb])")
PUNCT = {
    "p_virgul": ",", "p_noktali_virgul": ";", "p_iki_nokta": ":", "p_uc_nokta": "…",
    "p_unlem": "!", "p_soru": "?", "p_tire": "—", "p_tirnak": '"',
}


@cache
def key(word: str) -> str:
    return strip_circumflex(tr_lower(word))


@dataclass(frozen=True)
class FunctionWord:
    id: str
    forms: frozenset[str]


@cache
def function_words() -> tuple[FunctionWord, ...]:
    data = json.loads((SHARED / "lexicons" / "islev_sozcukleri.json").read_text(encoding="utf-8"))
    return tuple(FunctionWord(e["id"], frozenset(key(k) for k in e["kelimeler"])) for e in data["sözcükler"])


@cache
def origin_lexicon() -> dict[str, str]:
    p = SHARED / "lexicons" / "koken.json"
    return json.loads(p.read_text(encoding="utf-8"))["girdiler"] if p.exists() else {}


@cache
def feature_ids() -> tuple[str, ...]:
    spec = json.loads((SHARED / "features.json").read_text(encoding="utf-8"))
    ids: list[str] = []
    for f in spec["özellikler"]:
        if f["id"] == "işlev":
            ids.extend(fw.id for fw in function_words())
        else:
            ids.append(f["id"])
    return tuple(ids)


def _base(k: str) -> str:
    for sep in ("'", "-"):
        if sep in k:
            k = k.split(sep, 1)[0]
    return k


def origin(word: str, lexicon: dict[str, str]) -> str | None:
    """Spesifikasyon §Köken: tam eşleşme, yoksa en uzun gövde (yumuşamayla)."""
    k = _base(key(word))
    if k in lexicon:
        return lexicon[k]
    for length in range(len(k) - 1, max(STEM_MIN, len(k) - STEM_MAX_SUFFIX) - 1, -1):
        prefix = k[:length]
        if prefix in lexicon:
            return lexicon[prefix]
        hard = _HARDEN.get(prefix[-1])
        if hard and prefix[:-1] + hard in lexicon:
            return lexicon[prefix[:-1] + hard]
    return None


@cache
def _all_forms(fws: tuple[FunctionWord, ...]) -> frozenset[str]:
    return frozenset().union(*(fw.forms for fw in fws))


@lru_cache(maxsize=8192)
def tokens(text: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Kelimeler ve anahtarları; değerlendirmede aynı pasaj her katmanda yeniden işlenmesin diye önbellekli."""
    ws = tuple(words(text))
    return ws, tuple(key(w) for w in ws)


def origin_features(text: str, lexicon: dict[str, str], fws: tuple[FunctionWord, ...] | None = None,
                    memo: dict[str, str | None] | None = None) -> dict[str, float]:
    """`koken_ar_fa` ve `koken_diger` (100 kelimede). İşlev sözcükleri kökene bakılmadan atlanır.
    `memo`: aynı sözlükle çok pasaj işlenirken anahtar → köken önbelleği."""
    ws, keys = tokens(text)
    n = len(ws)
    if not n:
        return {"koken_ar_fa": 0.0, "koken_diger": 0.0}
    all_fw = _all_forms(function_words() if fws is None else fws)
    memo = {} if memo is None else memo
    ar_fa = other = 0
    for w, k in zip(ws, keys, strict=True):
        if k in all_fw:
            continue
        if k not in memo:
            memo[k] = origin(w, lexicon)
        o = memo[k]
        ar_fa += o in ("arapça", "farsça")
        other += o == "diğer"
    return {"koken_ar_fa": 100.0 * ar_fa / n, "koken_diger": 100.0 * other / n}


def _mattr(keys: tuple[str, ...]) -> float:
    n = len(keys)
    if n == 0:
        return 0.0
    if n < MATTR_WINDOW:
        return len(set(keys)) / n
    total = 0.0
    for i in range(n - MATTR_WINDOW + 1):
        total += len(set(keys[i:i + MATTR_WINDOW])) / MATTR_WINDOW
    return total / (n - MATTR_WINDOW + 1)


def extract(text: str, lexicon: dict[str, str] | None = None,
            fws: tuple[FunctionWord, ...] | None = None) -> dict[str, float]:
    """Normalize edilmiş bir pasajın özellikleri, `feature_ids()` sırasıyla."""
    lexicon = origin_lexicon() if lexicon is None else lexicon
    fws = function_words() if fws is None else fws
    ws, keys = tokens(text)
    n = len(ws)

    def per100(count: int) -> float:
        return 100.0 * count / n if n else 0.0

    sents = sentences(text)
    out: dict[str, float] = {}
    out["cumle_uzunlugu"] = sum(len(words(s)) for s in sents) / len(sents) if sents else 0.0
    out["kelime_uzunlugu"] = sum(letter_count(w) for w in ws) / n if n else 0.0
    out["uzun_kelime"] = per100(sum(1 for w in ws if letter_count(w) >= LONG_WORD))
    out["mattr"] = _mattr(keys)
    for fid, ch in PUNCT.items():
        out[fid] = per100(text.count(ch))
    for fw in fws:
        out[fw.id] = per100(sum(1 for k in keys if k in fw.forms))
    out.update(origin_features(text, lexicon, fws))
    out["ek_izafet"] = per100(sum(1 for k in keys if "-" in k and k.rsplit("-", 1)[1] in _IZAFET_TAILS))
    out["ek_arapca_kalip"] = per100(sum(1 for k in keys if len(k) >= 6 and _AR_PATTERN.search(k)))
    out["ek_mekte"] = per100(sum(1 for k in keys if _MEKTE.search(k)))
    return out


SNAPSHOT = SHARED / "fixtures" / "ozellikler_anlik.json"
SNAPSHOT_SOURCES = ("ask_i_memnu", "os_kasagi", "os_bomba")  # açık lisanslı (Vikikaynak) metinler
SNAPSHOT_PER_SOURCE = 4


def snapshot_texts() -> list[dict[str, str]]:
    """TS eşdeğerlik testi için metinler: fixture metinleri + açık lisanslı gerçek pasajlar."""
    from .normalize import split_paragraphs
    from .paths import DATA_DIR

    fx = json.loads((SHARED / "fixtures" / "ozellikler.json").read_text(encoding="utf-8"))
    items = [{"kaynak": f"fixture: {c['ad']}", "sözlük": "fixture", "metin": c["metin"]} for c in fx["vakalar"]]
    for src in SNAPSHOT_SOURCES:
        paras = split_paragraphs((DATA_DIR / "processed" / f"{src}.txt").read_text(encoding="utf-8"))
        long_paras = [p for p in paras if len(words(p)) >= 60][:SNAPSHOT_PER_SOURCE]
        items += [{"kaynak": f"vikikaynak: {src}", "sözlük": "gerçek", "metin": p} for p in long_paras]
    return items


def build_snapshot() -> dict:
    fx_lex = json.loads((SHARED / "fixtures" / "ozellikler.json").read_text(encoding="utf-8"))["sözlük"]
    items = snapshot_texts()
    for it in items:
        it["çıktı"] = extract(it["metin"], lexicon=fx_lex if it["sözlük"] == "fixture" else origin_lexicon())
    return {
        "açıklama": "Python çıktısının anlık görüntüsü (elle doğrulanmamış): TS'nin tüm özelliklerde Python'la "
                    "aynı sonucu verdiğini denetler. Özellik ya da sözlük değişince `python -m uslup.features anlik` "
                    "ile yeniden üretilir; pytest eski kalmışsa uyarır.",
        "özellikler": list(feature_ids()),
        "vakalar": items,
    }


def main(argv: list[str] | None = None) -> int:
    import argparse

    import pandas as pd

    from .paths import DATA_DIR

    ap = argparse.ArgumentParser(prog="python -m uslup.features")
    ap.add_argument("komut", nargs="?", default="derlem", choices=("derlem", "anlik"))
    if ap.parse_args(argv).komut == "anlik":
        SNAPSHOT.write_text(json.dumps(build_snapshot(), ensure_ascii=False, indent=1) + "\n",
                            encoding="utf-8", newline="\n")
        print(f"anlik goruntu -> {SNAPSHOT.relative_to(REPO_ROOT)}")
        return 0
    src = DATA_DIR / "yerel" / "corpus_tam.csv"
    df = pd.read_csv(src, dtype=str)
    ids = feature_ids()
    rows = []
    for text in df["paragraf"]:
        f = extract(text)
        rows.append([f[i] for i in ids])
    feats = pd.DataFrame(rows, columns=list(ids))
    out = pd.concat([df.drop(columns=["paragraf"]).reset_index(drop=True), feats], axis=1)
    dest: Path = DATA_DIR / "yerel" / "ozellikler.csv"
    out.to_csv(dest, index=False, encoding="utf-8", lineterminator="\n")
    print(f"{len(out)} pasaj x {len(ids)} ozellik -> {dest.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
