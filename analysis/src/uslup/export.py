"""Faz C: ana LR'yi web için dışa aktarır (TS karşılığı: web/src/lib/model.ts).

    python -m uslup.export   # → models/donem_lr_v1.json, shared/fixtures/model_tahmin.json

Model: tüm seçilmiş veride (yazar başına 60 pasaj, tohum 2027) eğitilmiş ana LR. Web özellikleri tam köken
sözlüğüyle (`shared/lexicons/koken.json`) çıkardığı için model de aynı sözlükle eğitilmiş olmalı; değilse hata.
Fixture: derlemden tohumlu 200 pasajın **yalnız özellik değerleri** (metin yok) + Python olasılıkları ve gerekçeleri.
"""

from __future__ import annotations

import json

import numpy as np
import pandas as pd

from .evaluate import final_model, load_dataset, top_contributions
from .features import SHARED, feature_ids, origin_lexicon
from .paths import DATA_DIR, REPO_ROOT

MODEL = REPO_ROOT / "models" / "donem_lr_v1.json"
FIXTURE = SHARED / "fixtures" / "model_tahmin.json"
N_FIXTURE = 200
CAP, SEED = 60, 2027


def model_dict(gs, ids: list[str], n_passages: int, n_authors: int) -> dict:
    pipe = gs.best_estimator_
    sc, lr = pipe.named_steps["olcek"], pipe.named_steps["lr"]
    spec = json.loads((SHARED / "features.json").read_text(encoding="utf-8"))
    lex = json.loads((SHARED / "lexicons" / "koken.json").read_text(encoding="utf-8"))
    return {
        "ad": "donem_lr_v1",
        "açıklama": "Dönem tahmini: standartlaştırma + çok sınıflı lojistik regresyon. Olasılık = softmax(W·z + b), "
                    "z = (x − ortalama) / ölçek. Özellik açıklamaları shared/features.json'da.",
        "derlem": "derlem-v1",
        "özellik_sürümü": spec["sürüm"],
        "köken_sözlüğü_sürümü": lex["sürüm"],
        "eğitim": {"pasaj": n_passages, "yazar": n_authors, "yazar_başına_tavan": CAP, "tohum": SEED,
                   "C": gs.best_params_["lr__C"]},
        "özellikler": ids,
        "sınıflar": [str(c) for c in lr.classes_],
        "ortalama": sc.mean_.tolist(),
        "ölçek": sc.scale_.tolist(),
        "katsayılar": lr.coef_.tolist(),
        "sabit": lr.intercept_.tolist(),
    }


def predict_proba(model: dict, x: np.ndarray) -> np.ndarray:
    """JSON modelinden olasılık (TS'deki hesabın Python eşi; testte sklearn ile karşılaştırılır)."""
    z = (x - np.asarray(model["ortalama"])) / np.asarray(model["ölçek"])
    s = z @ np.asarray(model["katsayılar"]).T + np.asarray(model["sabit"])
    e = np.exp(s - s.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)


def main() -> int:
    ds = load_dataset(DATA_DIR, CAP, SEED)
    gs, df, lex = final_model(ds, SEED)
    if lex != origin_lexicon():
        raise ValueError("son model tam köken sözlüğüyle eğitilmedi; web özellikleriyle tutarsız olur")
    ids = list(feature_ids())
    model = model_dict(gs, ids, len(df), df["yazar"].nunique())
    MODEL.parent.mkdir(exist_ok=True)
    MODEL.write_text(json.dumps(model, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

    sample = df.iloc[np.sort(np.random.default_rng(SEED).choice(len(df), size=N_FIXTURE, replace=False))]
    x = sample[ids]
    proba = gs.predict_proba(x)
    if not np.allclose(proba, predict_proba(model, x.to_numpy()), rtol=0, atol=1e-12):
        raise ValueError("JSON modeli sklearn ile aynı olasılığı vermiyor")
    pred = gs.predict(x)
    why = top_contributions(gs, x, pred)
    cases = [{"özellikler": dict(zip(ids, map(float, row), strict=True)),
              "olasılıklar": dict(zip(model["sınıflar"], map(float, p), strict=True)),
              "tahmin": str(t), "gerekçe": w.split(";")}
             for row, p, t, w in zip(x.to_numpy(), proba, pred, why, strict=True)]
    FIXTURE.write_text(json.dumps({"açıklama": "Python (sklearn) çıktısı: TS tahmininin aynı olasılık ve gerekçeyi "
                                                "verdiğini denetler. Yalnız özellik değerleri, metin yok. Üretim: "
                                                "python -m uslup.export",
                                   "model": model["ad"], "vakalar": cases}, ensure_ascii=False, indent=1) + "\n",
                       encoding="utf-8", newline="\n")
    print(f"{MODEL.relative_to(REPO_ROOT)} (C={model['eğitim']['C']}, {len(df)} pasaj); "
          f"{FIXTURE.relative_to(REPO_ROOT)} ({N_FIXTURE} vaka)")
    print(pd.Series(pred).value_counts().to_string())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
