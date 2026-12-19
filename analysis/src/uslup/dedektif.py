"""Faz D-2: Dedektif pasajları ve model tahminleri → models/dedektif_v1.json (web bunu yalnız gösterir).

    python -m uslup.dedektif

Kullanıcı kararı (19 Ara, PLAN §7): Vikikaynak'taki Ömer Seyfettin hikâyeleri (Millî Edebiyat) ve Aşk-ı Memnu
(Servet-i Fünun) — baskıları bilinmediği için derlemde değiller; burada yalnız oyun pasajı.
Kural (CLAUDE.md): tahmini yapan model pasajın yazarını eğitimde görmemiştir. Ömer Seyfettin derlemde yok →
tüm derlemle eğitilen LR; Aşk-ı Memnu → Halit Ziya'nın bütün pasajları çıkarılmış LR. Köken sözlüğü yalnız eğitim
eserlerinin adaylarıyla (`fold_lexicon`). Millî Edebiyat modelde sınıf değildir; web bunu açıklar.
"""

from __future__ import annotations

import json
import warnings

import numpy as np
import pandas as pd
from sklearn.exceptions import ConvergenceWarning

from .evaluate import (ORIGIN_FEATURES, check_disjoint, feature_model, fold_lexicon, lexicon_provenance,
                       load_dataset, origin_columns, top_contributions)
from .features import extract, feature_ids, origin_lexicon
from .kesif import external_passages
from .metadata import load_authors
from .paths import DATA_DIR, REPO_ROOT

SEED, CAP = 2027, 60
OUT = REPO_ROOT / "models" / "dedektif_v1.json"
# eser_id → (derlemdeki yazar adı ya da None, en çok kaç pasaj)
SOURCES = {
    "os_bomba": (None, None), "os_kasagi": (None, None), "os_kesik_biyik": (None, None),
    "ask_i_memnu": ("Halit Ziya Uşaklıgil", 20),
}


def _works() -> dict[str, dict[str, str]]:
    return {r["eser_id"]: r for r in pd.read_csv(DATA_DIR / "works.csv", dtype=str).fillna("").to_dict("records")}


def build(df: pd.DataFrame) -> dict:
    ids = list(feature_ids())
    entries, prov = origin_lexicon(), lexicon_provenance()
    works, authors = _works(), load_authors(DATA_DIR / "authors.csv")
    rng = np.random.default_rng(SEED)
    passages = []
    for eser, (exclude, limit) in SOURCES.items():
        w = works[eser]
        author = authors[w["yazar_id"]]
        if author.donem_onay != "evet":
            raise ValueError(f"{author.yazar}: dönem onaysız")
        train = df[df["yazar"] != exclude].copy() if exclude else df.copy()
        # dış pasajın yazarı ve eseri eğitimde olmamalı
        check_disjoint(train, pd.DataFrame({"yazar": [author.yazar], "eser_id": [eser]}))
        lex = fold_lexicon(entries, prov, set(train["eser_id"]))
        train[list(ORIGIN_FEATURES)] = origin_columns(train["paragraf"], lex)
        model = feature_model(SEED).fit(train[ids], train["dönem"], groups=train["yazar"])
        scaler = model.best_estimator_.named_steps["olcek"]
        texts = external_passages(eser)
        chosen = sorted(rng.choice(len(texts), size=limit, replace=False)) if limit and len(texts) > limit \
            else range(len(texts))
        x = pd.DataFrame([extract(texts[i], lex) for i in chosen])[ids]
        proba, classes = model.predict_proba(x), list(model.classes_)
        pred = [classes[i] for i in proba.argmax(axis=1)]
        reasons = top_contributions(model, x, np.array(pred))
        model_note = f"Bu tahmini yapan model {author.yazar} imzalı hiçbir metni eğitimde görmedi" + (
            " (yazar derlemde yok)" if not exclude else " (yazarın derlemdeki metinleri çıkarılarak eğitildi)")
        for row, i in enumerate(chosen):
            passages.append({
                "id": f"{eser}-{i + 1:04d}", "eser": w["eser"], "yazar": author.yazar, "yil": w["yıl"],
                "kaynak_url": w["kaynak_url"], "lisans": w["lisans"], "dogru_donem": author.donem,
                "metin": texts[i],
                "model": {
                    "aciklama": model_note, "donem": pred[row],
                    "olasiliklar": {c: float(proba[row, k]) for k, c in enumerate(classes)},
                    "gerekceler": [{"id": f, "deger": float(x.iloc[row][f]),
                                    "ortalama": float(scaler.mean_[ids.index(f)])} for f in reasons[row].split(";")],
                },
            })
    return {"sürüm": 1, "not": __doc__.split("\n\n")[0], "tohum": SEED, "pasajlar": passages}


def main() -> int:
    ds = load_dataset(DATA_DIR, CAP, SEED)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ConvergenceWarning)
        data = build(ds.df)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    n = pd.Series([(p["dogru_donem"], p["model"]["donem"]) for p in data["pasajlar"]]).value_counts()
    print(n.to_string())
    print(f"{len(data['pasajlar'])} pasaj -> {OUT.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
