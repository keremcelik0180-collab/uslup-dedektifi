"""Faz B-2 ve B-3: ikinci soru (eski/yeni) ve duyarlılık analizleri. PLAN Faz B'de önceden sabitlendi.

Hepsi ana LR ile (`feature_model`), aynı yazar dışarıda düzende; yalnız veri değişir:
- `eski_yeni`: Tanzimat + Servet-i Fünun = Eski, Erken Cumhuriyet = Yeni.
- `yz_cevrimyazisiz`: YZ çevrimyazısı eserler çıkarılır; ardından < 2 yazarlı dönemler düşer (raporda yazılır).
- `tavan_30`, `tavan_yok`: yazar başına pasaj tavanı 30 / sınırsız (ana: 60).
"""

from __future__ import annotations

import argparse

import pandas as pd
from sklearn.model_selection import LeaveOneGroupOut

from .evaluate import (ORIGIN_FEATURES, Dataset, author_bootstrap, author_vote, chance_macro_f1, check_disjoint,
                       feature_model, fold_lexicon, lexicon_provenance, load_dataset, macro_f1,
                       min_two_authors, origin_columns)
from .features import feature_ids, origin_lexicon
from .paths import DATA_DIR

OLD, NEW = "Eski (Tanzimat + Servet-i Fünun)", "Yeni (Erken Cumhuriyet)"
VARIANTS = {
    "ana": "Ana değerlendirme (karşılaştırma için; yazar başına 60 pasaj)",
    "eski_yeni": "İki sınıf: Tanzimat + Servet-i Fünun = Eski, Erken Cumhuriyet = Yeni",
    "yz_cevrimyazisiz": "YZ çevrimyazısı eserler çıkarılmış",
    "tavan_30": "Yazar başına en çok 30 pasaj",
    "tavan_yok": "Yazar başına pasaj sınırı yok",
}


def lr_folds(df: pd.DataFrame, seed: int) -> pd.DataFrame:
    """Yalnız ana LR ile yazar dışarıda tahmin (köken sözlüğü katman başına, `check_disjoint` her katmanda)."""
    ids = list(feature_ids())
    entries, prov = origin_lexicon(), lexicon_provenance()
    out = []
    for train_idx, test_idx in LeaveOneGroupOut().split(df, groups=df["yazar"]):
        train, test = df.iloc[train_idx].copy(), df.iloc[test_idx].copy()
        check_disjoint(train, test)
        lex = fold_lexicon(entries, prov, set(train["eser_id"]))
        for part in (train, test):
            part[list(ORIGIN_FEATURES)] = origin_columns(part["paragraf"], lex)
        model = feature_model(seed).fit(train[ids], train["dönem"], groups=train["yazar"])
        out.append(pd.DataFrame({"yazar": test["yazar"].to_numpy(), "gercek": test["dönem"].to_numpy(),
                                 "tahmin": model.predict(test[ids]), "model": "lr"}))
    return pd.concat(out, ignore_index=True)


def _yz_works() -> set[str]:
    from .edition import edition_group

    works = pd.read_csv(DATA_DIR / "works.csv", dtype=str, keep_default_na=False)
    return {r.eser_id for r in works.itertuples() if edition_group(r.kaynak, r.edisyon) == "YZ çevrimyazısı"}


def variant_data(name: str, ds: Dataset, args: argparse.Namespace) -> tuple[pd.DataFrame, list[str]]:
    if name == "eski_yeni":
        return ds.df.assign(dönem=ds.df["dönem"].map(lambda d: NEW if d == "Erken Cumhuriyet" else OLD)), []
    if name == "yz_cevrimyazisiz":
        return min_two_authors(ds.df[~ds.df["eser_id"].isin(_yz_works())])
    cap = 30 if name == "tavan_30" else 10**9
    d = load_dataset(DATA_DIR, cap, args.tohum)
    return d.df, d.excluded


def row(name: str, pred: pd.DataFrame, excluded: list[str], reps: int, seed: int) -> dict:
    labels = sorted(pred["gercek"].unique())
    lo, hi = author_bootstrap(pred, labels, reps, seed)
    v = author_vote(pred)
    return {"analiz": name, "açıklama": VARIANTS[name], "sınıf": len(labels), "yazar": pred["yazar"].nunique(),
            "pasaj": len(pred), "makro_f1": macro_f1(pred, labels), "f1_alt_%95": lo, "f1_ust_%95": hi,
            "sans": chance_macro_f1(pred["gercek"]), "yazar_oylama_dogru": f"{int(v['dogru'].sum())}/{len(v)}",
            "dışlanan": "; ".join(excluded) or "—"}


def run_sensitivity(ds: Dataset, main_pred: pd.DataFrame, args: argparse.Namespace) -> pd.DataFrame:
    rows = [row("ana", main_pred[main_pred["model"] == "lr"], ds.excluded, args.bootstrap, args.tohum)]
    for name in list(VARIANTS)[1:]:
        df, excluded = variant_data(name, ds, args)
        rows.append(row(name, lr_folds(df, args.tohum), excluded, args.bootstrap, args.tohum))
    return pd.DataFrame(rows)
