"""Köken sözlüğü: kelime → köken dili, kaynak TDK Güncel Türkçe Sözlük (sozluk.gov.tr).

Yöntem (sızıntıya karşı):
1. Aday kelimeler **dönem etiketine bakılmadan** seçilir: her eserin en sık `--n` kelimesi (küçük harf,
   şapkasız, ≥ 3 harf). Hangi kelimenin hangi eserden aday olduğu `data/koken_adaylar.csv`'ye yazılır;
   Aşama 3'te her katmanda yalnız eğitim eserlerinden gelen adaylarla sözlük yeniden kurulabilir.
2. Her aday TDK'da aranır; ham yanıt `data/yerel/raw/tdk/` altında önbelleğe alınır (tekrar istek yok).
3. TDK'nın "lisan" alanı: boşsa Türkçe; "Arapça…"/"Farsça…" ile başlıyorsa AR/FA; başka dilse "diğer".
   Aynı yazılışın birden çok maddesi farklı köken veriyorsa kelime **belirsiz** sayılır ve sözlüğe girmez.
4. Sözlükte bulunmayan (çekimli vb.) adaylar atlanır. Sözlük sonuçlara bakılarak elle değiştirilmez.

Komutlar:
    python -m uslup.lexicon adaylar [--n 300]
    python -m uslup.lexicon getir          # ağ: TDK, ~1 istek/sn
    python -m uslup.lexicon kur            # → shared/lexicons/koken.json
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
import http.client
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

from .paths import DATA_DIR, REPO_ROOT
from .text import strip_circumflex, tr_lower, words

TDK_URL = "https://sozluk.gov.tr/gts?ara="
USER_AGENT = "UslupDedektifi/0.1 (educational research; low request rate)"
CANDIDATES = DATA_DIR / "koken_adaylar.csv"
CACHE_DIR = DATA_DIR / "yerel" / "raw" / "tdk"
OUT = REPO_ROOT / "shared" / "lexicons" / "koken.json"
MIN_LEN = 3
ORIGINS = ("türkçe", "arapça", "farsça", "diğer")


def key(word: str) -> str:
    """Sözlük anahtarı: Türkçe küçük harf + şapkasız."""
    return strip_circumflex(tr_lower(word))


def select_candidates(texts_by_work: dict[str, str], n: int) -> dict[str, set[str]]:
    """Her eserin en sık n kelimesi (eşitlikte alfabetik) → {kelime: {eser_id, ...}}."""
    picked: dict[str, set[str]] = defaultdict(set)
    for eser_id, text in texts_by_work.items():
        counts = Counter(k for w in words(text) if len(k := key(w)) >= MIN_LEN and "-" not in k and "'" not in k)
        for w, _ in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:n]:
            picked[w].add(eser_id)
    return dict(picked)


def classify(entries: list[dict]) -> str | None:
    """TDK yanıtındaki maddelerden köken. Tutarsızsa None (belirsiz)."""
    origins = set()
    for e in entries:
        if str(e.get("ozel_mi", "0")) == "1":  # özel ad maddeleri atlanır
            continue
        lisan = (e.get("lisan") or "").strip()
        if not lisan:
            origins.add("türkçe")
        elif lisan.startswith("Arapça"):
            origins.add("arapça")
        elif lisan.startswith("Farsça"):
            origins.add("farsça")
        else:
            origins.add("diğer")
    return origins.pop() if len(origins) == 1 else None


def _cache_path(word: str) -> Path:
    return CACHE_DIR / f"{word}.json"


class FetchError(Exception):
    """TDK 4 denemede yanıt vermedi; kelime önbelleğe yazılmadı (yok sayılmaz, sonra yeniden denenir)."""


def fetch(word: str) -> list[dict] | None:
    """TDK yanıtı (önbellekli). Bulunamazsa None."""
    p = _cache_path(word)
    if not p.exists():
        req = urllib.request.Request(TDK_URL + urllib.parse.quote(word), headers={"User-Agent": USER_AGENT})
        body = None
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=30) as r:
                    body = r.read().decode("utf-8")
                break
            except (OSError, http.client.HTTPException) as exc:  # URLError, bağlantı kopması, zaman aşımı
                print(f"  yeniden deneme {word}: {exc}", file=sys.stderr)
                time.sleep(5 * (attempt + 1))
        if body is None:
            # Önbelleğe yazılmaz: sonraki çalıştırmada yeniden denenir, `kur` "önbellekte yok" sayar.
            raise FetchError(word)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body, encoding="utf-8")
        time.sleep(1.0)
    data = json.loads(p.read_text(encoding="utf-8"))
    return data if isinstance(data, list) else None


def _load_candidates() -> dict[str, list[str]]:
    with CANDIDATES.open(encoding="utf-8", newline="") as f:
        return {r["kelime"]: r["eserler"].split() for r in csv.DictReader(f)}


# İsim çekim ekleri (çoğul, iyelik, hâl, ilgi, ek-fiil); uzundan kısaya denenir. Fiil gövdeleri hedeflenmez:
# Arapça/Farsça alıntılar Türkçede çoğunlukla ad olarak ("tahkik etmek") kullanılır.
NOUN_SUFFIXES = tuple(sorted(set("""
larından lerinden larında lerinde larına lerine larını lerini ların lerin ları leri lar ler
sından sinden sundan sünden sında sinde sunda sünde sına sine suna süne sını sini sunu sünü
ından inden undan ünden ında inde unda ünde ına ine una üne ını ini unu ünü nın nin nun nün
dan den tan ten da de ta te ya ye yı yi yu yü sı si su sü ın in un ün ı i u ü a e
yla yle la le dır dir dur dür tır tir tur tür ki
""".split()), key=lambda s: (-len(s), s)))
STEM_MIN_LEN = 3
MAX_STRIPS = 3


def stem_guesses(word: str) -> list[str]:
    """TDK'da bulunamayan çekimli kelime için gövde tahminleri (önce en az ek atılmış olan).

    Her adımda en uzun uyan ek atılır (gövde ≥ 3 harf kalmalı); sert ünsüz yumuşamışsa ("kitab")
    sert biçim ("kitap") de denenir.
    """
    guesses: list[str] = []
    w = word
    for _ in range(MAX_STRIPS):
        for s in NOUN_SUFFIXES:
            if w.endswith(s) and len(w) - len(s) >= STEM_MIN_LEN:
                w = w[: -len(s)]
                break
        else:
            break
        guesses.append(w)
        if w[-1] in _HARDEN:
            guesses.append(w[:-1] + _HARDEN[w[-1]])
    return list(dict.fromkeys(g for g in guesses if g != word))


_HARDEN = {"b": "p", "c": "ç", "d": "t", "ğ": "k"}
STEMS = DATA_DIR / "koken_govdeler.csv"


def find_stems(candidates: dict[str, list[str]]) -> dict[str, tuple[set[str], set[str]]]:
    """TDK'da bulunmayan adaylar için ilk bulunan gövde → (kaynak kelimeler, eserler). Ağ kullanır (önbellekli)."""
    stems: dict[str, tuple[set[str], set[str]]] = {}
    for w in sorted(candidates):
        try:
            if fetch(w) is not None:
                continue
            for g in stem_guesses(w):
                if g in candidates:  # aday olarak zaten sorgulandı
                    if fetch(g) is not None:
                        break
                    continue
                if fetch(g) is not None:
                    src, works = stems.setdefault(g, (set(), set()))
                    src.add(w)
                    works.update(candidates[w])
                    break
        except FetchError as exc:
            print(f"  ATLANDI {w} (yanıt yok: {exc})", file=sys.stderr)
    return stems


def _load_stems() -> dict[str, list[str]]:
    if not STEMS.exists():
        return {}
    with STEMS.open(encoding="utf-8", newline="") as f:
        return {r["govde"]: r["eserler"].split() for r in csv.DictReader(f)}


def build(candidates: dict[str, list[str]]) -> dict:
    entries: dict[str, str] = {}
    stats = Counter()
    stems = _load_stems()
    for w in sorted(set(candidates) | set(stems)):
        if not _cache_path(w).exists():
            stats["önbellekte yok"] += 1
            continue
        data = fetch(w)
        if data is None:
            stats["TDK'da yok"] += 1
            continue
        origin = classify(data)
        if origin is None:
            stats["belirsiz"] += 1
            continue
        entries[w] = origin
        stats[origin] += 1
        if w in stems and w not in candidates:
            stats["gövde tahmininden"] += 1
    return {
        "sürüm": 6,  # 2 (8 Ara): adaylar 10 eserlik derlemden (Mai ve Siyah 1-2 dahil); 3 (8 Ara): Eylül TDK tam metin; 4 (8 Ara): Mai ve Siyah 3; 5 (8 Ara): Araba Sevdası Özgür; 6 (9 Ara): Salon Köşelerinde 1. tefrika
        "kaynak": "TDK Güncel Türkçe Sözlük, https://sozluk.gov.tr (madde 'lisan' alanı)",
        "erişim": date.today().isoformat(),
        "yöntem": "Adaylar: her eserin en sık kelimeleri, dönem etiketine bakılmadan (data/koken_adaylar.csv). "
                  "TDK'da bulunamayan çekimli adaylar için isim çekim ekleri atılarak gövde arandı "
                  "(data/koken_govdeler.csv). Boş lisan = türkçe; Arapça/Farsça ile başlayan = arapça/farsça; diğer diller = diğer; "
                  "maddeler arası tutarsız köken = sözlüğe alınmadı.",
        "anahtar": "tr_lower + strip_circumflex (shared/spec/metin_kurallari.md)",
        "istatistik": dict(sorted(stats.items())),
        "girdiler": entries,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m uslup.lexicon")
    ap.add_argument("komut", choices=("adaylar", "getir", "kur"))
    ap.add_argument("--n", type=int, default=300)
    args = ap.parse_args(argv)
    if args.komut == "adaylar":
        import pandas as pd

        df = pd.read_csv(DATA_DIR / "yerel" / "corpus_tam.csv", dtype=str)
        texts = df.groupby("eser_id")["paragraf"].apply(lambda s: "\n\n".join(s)).to_dict()
        picked = select_candidates(texts, args.n)
        with CANDIDATES.open("w", encoding="utf-8", newline="") as f:
            wr = csv.writer(f, lineterminator="\n")
            wr.writerow(["kelime", "eserler"])
            for w in sorted(picked):
                wr.writerow([w, " ".join(sorted(picked[w]))])
        print(f"{len(picked)} aday ({len(texts)} eser x en çok {args.n}) -> {CANDIDATES.relative_to(REPO_ROOT)}")
    elif args.komut == "getir":
        cands = _load_candidates()
        todo = [w for w in sorted(cands) if not _cache_path(w).exists()]
        print(f"{len(cands)} aday, {len(todo)} tanesi önbellekte yok")
        for i, w in enumerate(todo, 1):
            try:
                fetch(w)
            except FetchError:
                print(f"  ATLANDI {w}: yanıt yok", file=sys.stderr)
            if i % 50 == 0:
                print(f"  {i}/{len(todo)}", flush=True)
        print("gövde tahmini turu", flush=True)
        stems = find_stems(cands)
        with STEMS.open("w", encoding="utf-8", newline="") as f:
            wr = csv.writer(f, lineterminator="\n")
            wr.writerow(["govde", "kaynak_kelimeler", "eserler"])
            for g in sorted(stems):
                src, works = stems[g]
                wr.writerow([g, " ".join(sorted(src)), " ".join(sorted(works))])
        print(f"{len(stems)} gövde -> {STEMS.relative_to(REPO_ROOT)}")
    else:
        lex = build(_load_candidates())
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(lex, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(f"{len(lex['girdiler'])} girdi -> {OUT.relative_to(REPO_ROOT)}  {lex['istatistik']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
