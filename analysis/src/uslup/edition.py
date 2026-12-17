"""Faz B-3 şişirme kontrolü — edisyon tahmini deneyi.

Soru: 55 özellik metnin *hangi baskıdan* geldiğini (yayınevi / kaynak türü) dönemden bağımsız olarak ele veriyor
mu? Veriyorsa dönem modeli dönem yerine baskıyı öğreniyor olabilir (CLAUDE.md: edisyon karışması).

Bu derlemde edisyon çoğunlukla yazarla aynı şeydir (her yazarın tek baskısı var). Yazar dışarıda doğrulamayla
ancak **en az 2 yazarı olan edisyon grupları** sınanabilir (dönem değerlendirmesiyle aynı kural). Yöntem:

- `ham`: özellikler olduğu gibi → edisyon. Dönemle karışık: yüksek başarı tek başına bir şey söylemez.
- `donem_artigi`: her özellikten pasajın döneminin ortalaması çıkarılır; ortalama **yalnız eğitim katmanından**
  (test yazarı dışındaki *bütün* yazarlar, edisyon grubu sınanamayanlar da dahil) hesaplanır. Böylece dönem farkı silinir, geriye "aynı dönemdeki diğer yazarlardan sapma" kalır. Bu sapmadan
  edisyon şanstan belirgin iyi tahmin ediliyorsa → uyarı.

Model sabittir (ölçekleyici + dengeli LR, C=1): eğitimde 3–4 yazar kaldığından iç döngüde hiperparametre
ayarı yapılamaz (iç katmanlarda sınıf eksik kalır). Köken sözlüğü her katmanda yalnız eğitim eserlerinden.
"""

from __future__ import annotations

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from .evaluate import ORIGIN_FEATURES, check_disjoint, fold_lexicon, lexicon_provenance, origin_columns
from .features import feature_ids, origin_lexicon

PUBLISHERS = (  # edisyon metninde geçen ad → grup (ilk eşleşen)
    ("Yapı Kredi", "YKY"),
    ("Can Yayınları", "Can"),
    ("Ötüken", "Ötüken"),
    ("Anadolu Üniversitesi", "Anadolu Üniv."),
    ("Türk Dil Kurumu", "TDK"),
)
VARIANTS = ("ham", "donem_artigi")


def edition_group(kaynak: str, edisyon: str) -> str:
    """Eserin edisyon grubu: kaynak türü, yayınevi PDF'lerinde yayınevi."""
    if kaynak == "docx" or (kaynak == "elle" and "YZ çevrimyazısı" in edisyon):
        return "YZ çevrimyazısı"
    if kaynak == "pdf_ocr":
        return "OCR tarama"
    if kaynak in ("vikikaynak", "elle"):
        return "Vikikaynak" if kaynak == "vikikaynak" else "elle"
    for name, group in PUBLISHERS:
        if name in edisyon:
            return group
    return "diğer yayınevi"


def period_residuals(train: pd.DataFrame, test: pd.DataFrame, cols: list[str],
                     pool: pd.DataFrame | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Her satırdan kendi döneminin ortalamasını çıkar; ortalama `pool`'dan (verilmezse `train`'den) hesaplanır.
    `pool` test satırı içermemeli. Test döneminin havuzda örneği yoksa ValueError."""
    means = (train if pool is None else pool).groupby("dönem")[cols].mean()
    missing = (set(test["dönem"]) | set(train["dönem"])) - set(means.index)
    if missing:
        raise ValueError(f"test döneminin eğitimde örneği yok: {sorted(missing)}")
    def sub(part: pd.DataFrame) -> pd.DataFrame:
        return part[cols] - means.loc[part["dönem"]].to_numpy()
    return sub(train), sub(test)


def _model() -> Pipeline:
    return Pipeline([("olcek", StandardScaler()),
                     ("lr", LogisticRegression(C=1.0, class_weight="balanced", max_iter=5000))])


def run_edition(df: pd.DataFrame, works: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Yazar dışarıda edisyon tahmini. Döner: pasaj tahminleri, sınanamayan gruplar (gerekçeli)."""
    ed = {r.eser_id: edition_group(r.kaynak, r.edisyon) for r in works.itertuples()}
    full = df.assign(edisyon=df["eser_id"].map(ed)).reset_index(drop=True)
    n_auth = full.groupby("edisyon")["yazar"].nunique()
    skipped = [f"{g}: {n} yazar" for g, n in n_auth.items() if n < 2]
    evaluable = full["edisyon"].isin(n_auth[n_auth >= 2].index)
    if full.loc[evaluable, "edisyon"].nunique() < 2:
        return pd.DataFrame(), skipped
    ids = list(feature_ids())
    entries, prov = origin_lexicon(), lexicon_provenance()
    out = []
    for author in sorted(full.loc[evaluable, "yazar"].unique()):
        pool = full[full["yazar"] != author].copy()            # test yazarı hiçbir hesaba girmez
        test = full[full["yazar"] == author].copy()
        check_disjoint(pool, test)
        lex = fold_lexicon(entries, prov, set(pool["eser_id"]))
        for part in (pool, test):
            part[list(ORIGIN_FEATURES)] = origin_columns(part["paragraf"], lex)
        train = pool[evaluable[pool.index]]
        if train["edisyon"].nunique() < 2:
            continue
        for variant in VARIANTS:
            if variant == "ham":
                xtr, xte = train[ids], test[ids]
            else:
                xtr, xte = period_residuals(train, test, ids, pool=pool)
            p = _model().fit(xtr, train["edisyon"]).predict(xte)
            out.append(pd.DataFrame({"pasaj_id": test["pasaj_id"].to_numpy(), "yazar": test["yazar"].to_numpy(),
                                     "dönem": test["dönem"].to_numpy(), "gercek": test["edisyon"].to_numpy(),
                                     "varyant": variant, "tahmin": p}))
    return pd.concat(out, ignore_index=True), skipped


def summarize_edition(pred: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Boş tahminde (sınanabilir grup yok) boş tablolar. Varyant başına makro-F1, doğruluk, sınıf başına duyarlılık, yazar oylaması; yazar başına doğruluk ve oy.

    Gruplar çok dengesiz olduğundan (YKY pasajları çoğunlukta) makro-F1 tek başına okunmaz: `cogunluk` satırı
    (hep en sık grup) taban çizgisidir; asıl ölçü azınlık grubunun duyarlılığı ve yazar oylamasıdır."""
    if pred.empty:
        return pd.DataFrame(), pd.DataFrame()
    labels = sorted(pred["gercek"].unique())
    first = pred[pred["varyant"] == pred["varyant"].iloc[0]]
    majority = first["gercek"].value_counts().idxmax()
    variants = [("cogunluk", first.assign(tahmin=majority))] + list(pred.groupby("varyant", sort=False))
    rows, per_author = [], []
    for variant, p in variants:
        acc = (p["tahmin"] == p["gercek"])
        votes = p.groupby("yazar").apply(lambda g: g["tahmin"].value_counts().idxmax() == g["gercek"].iloc[0])
        row = {"varyant": variant,
               "makro_f1": float(f1_score(p["gercek"], p["tahmin"], labels=labels, average="macro",
                                          zero_division=0)),
               "dogruluk": float(acc.mean())}
        for lab in labels:
            row[f"duyarlilik_{lab}"] = float(acc[p["gercek"] == lab].mean())
        row["yazar_oylama_dogru"] = f"{int(votes.sum())}/{len(votes)}"
        rows.append(row)
        if variant == "cogunluk":
            continue
        for author, g in p.groupby("yazar", sort=True):
            per_author.append({"varyant": variant, "yazar": author, "dönem": g["dönem"].iloc[0],
                               "gercek": g["gercek"].iloc[0], "oy": g["tahmin"].value_counts().idxmax(),
                               "pasaj_dogrulugu": float((g["tahmin"] == g["gercek"]).mean()), "pasaj": len(g)})
    return pd.DataFrame(rows), pd.DataFrame(per_author)
