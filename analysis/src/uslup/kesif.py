"""SONRADAN EKLENDİ (19 Ara 2026, derlem dondurulduktan ve ana sonuç yazıldıktan sonra): keşif analizleri.

    python -m uslup.kesif  →  reports/kesif.md, reports/kesif_*.csv

Ana sonuç (LR, tek pasaj, makro-F1 0,606) DEĞİŞMEZ; bu dosyadaki hiçbir sayı ana model seçimine geri beslenmez.
Denenenlerin tamamı aşağıda önceden listelendi ve hepsi raporlanır (seçici raporlama yok):

1. Birleştirme: aynı eserden k pasajın (k = 1, 3, 5, 10) katman dışı olasılıkları ortalanır → "daha uzun metin
   verilince doğruluk ne olur?" Laboratuvar'da uzun metni pasajlara bölüp ortalamanın gerekçesi.
2. Modeller: lr, agac, karakter (evaluate ile aynı tanımlar) ve üçünün olasılık ortalaması (topluluk).
3. Dış metinler (açık Vikikaynak transkripsiyonları, derlemde değiller): Aşk-ı Memnu, Halit Ziya **çıkarılmış**
   veriyle eğitilen LR ile (görülmemiş yazar); Ömer Seyfettin hikâyeleri (Millî Edebiyat: modelde sınıf yok,
   yalnız dağılım). Vikikaynak baskısı bilinmiyor (sadeleştirilmiş olabilir) → yalnız gösterge.

Sızıntı önlemleri evaluate ile aynı: yazar dışarıda, `check_disjoint`, katman başına köken sözlüğü, iç içe gruplu CV.
"""

from __future__ import annotations

import warnings

import numpy as np
import pandas as pd
from sklearn.exceptions import ConvergenceWarning
from sklearn.model_selection import LeaveOneGroupOut

from .evaluate import (ORIGIN_FEATURES, REPORTS, author_bootstrap, char_model, chance_macro_f1, check_disjoint,
                       feature_model, fold_lexicon, lexicon_provenance, load_dataset, macro_f1, origin_columns,
                       tree_model)
from .features import extract, feature_ids, origin_lexicon
from .normalize import split_paragraphs
from .paths import DATA_DIR
from .segment import make_passages

SEED, CAP, REPS = 2027, 60, 2000
KS = (1, 3, 5, 10)
MODELS = ("lr", "agac", "karakter", "topluluk")
EXTERNAL = {  # eser_id → (derlemdeki yazar adı ya da None, beklenen dönem ya da None)
    "ask_i_memnu": ("Halit Ziya Uşaklıgil", "Servet-i Fünun"),
    "os_bomba": (None, None), "os_kasagi": (None, None), "os_kesik_biyik": (None, None),
}


def _fold_frames(df: pd.DataFrame, train_idx, test_idx, entries, prov):
    train, test = df.iloc[train_idx].copy(), df.iloc[test_idx].copy()
    check_disjoint(train, test)
    lex = fold_lexicon(entries, prov, set(train["eser_id"]))
    for part in (train, test):
        part[list(ORIGIN_FEATURES)] = origin_columns(part["paragraf"], lex)
    return train, test


def oof_proba(df: pd.DataFrame) -> pd.DataFrame:
    """Yazar dışarıda katman dışı olasılıklar: her satır bir pasaj × model, sütunlar sınıflar."""
    ids = list(feature_ids())
    entries, prov = origin_lexicon(), lexicon_provenance()
    labels = sorted(df["dönem"].unique())
    out = []
    for train_idx, test_idx in LeaveOneGroupOut().split(df, groups=df["yazar"]):
        train, test = _fold_frames(df, train_idx, test_idx, entries, prov)
        y, g = train["dönem"].to_numpy(), train["yazar"].to_numpy()
        probs = {
            "lr": feature_model(SEED).fit(train[ids], y, groups=g).predict_proba(test[ids]),
            "agac": tree_model(SEED).fit(train[ids], y, groups=g).predict_proba(test[ids]),
            "karakter": char_model(SEED).fit(train["paragraf"], y, groups=g).predict_proba(test["paragraf"]),
        }
        probs["topluluk"] = np.mean(list(probs.values()), axis=0)  # sınıf sırası hep `labels` (sklearn sıralar)
        for name, p in probs.items():
            frame = pd.DataFrame(p, columns=labels)
            frame.insert(0, "model", name)
            for c in ("pasaj_id", "yazar", "eser_id"):
                frame.insert(1, c, test[c].to_numpy())
            frame.insert(1, "gercek", test["dönem"].to_numpy())
            out.append(frame)
    return pd.concat(out, ignore_index=True)


def aggregate(proba: pd.DataFrame, k: int, labels: list[str]) -> pd.DataFrame:
    """Aynı eserin pasajları sırayla k'lık gruplara bölünür (eksik son grup atılır), olasılıklar ortalanır."""
    rows = []
    for (model, eser), g in proba.groupby(["model", "eser_id"], sort=True):
        g = g.sort_values("pasaj_id")
        for i in range(0, len(g) - k + 1, k):
            chunk = g.iloc[i:i + k]
            mean = chunk[labels].mean().to_numpy()
            rows.append({"model": model, "eser_id": eser, "yazar": chunk["yazar"].iloc[0],
                         "gercek": chunk["gercek"].iloc[0], "tahmin": labels[int(np.argmax(mean))]})
    return pd.DataFrame(rows)


def aggregation_table(proba: pd.DataFrame) -> pd.DataFrame:
    labels = sorted(proba["gercek"].unique())
    rows = []
    for k in KS:
        agg = aggregate(proba, k, labels)
        for m in MODELS:
            p = agg[agg["model"] == m]
            lo, hi = author_bootstrap(p, labels, REPS, SEED)
            rows.append({"model": m, "k_pasaj": k, "ornek": len(p), "makro_f1": macro_f1(p, labels),
                         "f1_alt_%95": lo, "f1_ust_%95": hi, "dogruluk": float((p["gercek"] == p["tahmin"]).mean()),
                         "sans": chance_macro_f1(p["gercek"])})
    return pd.DataFrame(rows)


def external_passages(eser_id: str) -> list[str]:
    text = (DATA_DIR / "processed" / f"{eser_id}.txt").read_text(encoding="utf-8")
    return make_passages(split_paragraphs(text))


def external_table(df: pd.DataFrame) -> pd.DataFrame:
    ids = list(feature_ids())
    entries, prov = origin_lexicon(), lexicon_provenance()
    rows = []
    for eser, (author, expected) in EXTERNAL.items():
        train = df[df["yazar"] != author].copy() if author else df.copy()
        if eser in set(train["eser_id"]):
            raise RuntimeError(f"dış metin derlemde: {eser}")
        lex = fold_lexicon(entries, prov, set(train["eser_id"]))
        train[list(ORIGIN_FEATURES)] = origin_columns(train["paragraf"], lex)
        model = feature_model(SEED).fit(train[ids], train["dönem"], groups=train["yazar"])
        passages = external_passages(eser)
        x = pd.DataFrame([extract(p, lex) for p in passages])[ids]
        proba = model.predict_proba(x)
        classes = list(model.classes_)
        pred = [classes[i] for i in proba.argmax(axis=1)]
        row = {"eser_id": eser, "yazar_egitimde": "hayır" if author or eser.startswith("os_") else "?",
               "beklenen": expected or "Millî Edebiyat (modelde sınıf yok)", "pasaj": len(passages)}
        for c in classes:
            row[f"pasaj_{c}"] = sum(p == c for p in pred)
        row["ortalama_olasilik_tahmini"] = classes[int(proba.mean(axis=0).argmax())]
        if expected:
            row["pasaj_dogrulugu"] = float(np.mean([p == expected for p in pred]))
        rows.append(row)
    return pd.DataFrame(rows)


def write(agg: pd.DataFrame, ext: pd.DataFrame) -> None:
    agg.to_csv(REPORTS / "kesif_birlestirme.csv", index=False, encoding="utf-8", lineterminator="\n")
    ext.to_csv(REPORTS / "kesif_dis_metin.csv", index=False, encoding="utf-8", lineterminator="\n")
    f = lambda v: f"{v:.3f}".replace(".", ",")  # noqa: E731
    lines = [
        "# Keşif analizleri — SONRADAN EKLENDİ (19 Ara 2026)",
        "",
        "Ana sonuç değişmez (LR, tek pasaj). Buradaki karşılaştırmalar derlem dondurulduktan ve ana sonuç "
        "görüldükten sonra yapıldı; denenen her şey raporlandı. Çoklu karşılaştırma nedeniyle en iyi satır "
        "iyimser bir tahmindir. Üretim: `python -m uslup.kesif`.",
        "",
        "## 1. Birden çok pasajı birleştirmek (aynı eser, katman dışı olasılık ortalaması)",
        "",
        "| model | k pasaj | örnek | makro-F1 [%95 GA] | doğruluk | şans |",
        "|---|---|---|---|---|---|",
    ]
    for r in agg.to_dict("records"):
        lines.append(f"| {r['model']} | {r['k_pasaj']} | {r['ornek']} | {f(r['makro_f1'])} "
                     f"[{f(r['f1_alt_%95'])}–{f(r['f1_ust_%95'])}] | {f(r['dogruluk'])} | {f(r['sans'])} |")
    lines += ["", "## 2. Dış metinler (derlemde olmayan açık Vikikaynak metinleri; ana LR tanımı)", "",
              "Aşk-ı Memnu için model Halit Ziya'nın bütün pasajları çıkarılarak eğitildi (görülmemiş yazar). "
              "Vikikaynak baskısı bilinmiyor; derlemden bu yüzden dışlanmıştı → yalnız gösterge.", "",
              "| eser | beklenen | pasaj | pasaj tahminleri | olasılık ortalamasıyla tek tahmin |",
              "|---|---|---|---|---|"]
    for r in ext.to_dict("records"):
        dist = ", ".join(f"{k[6:]} {int(v)}" for k, v in r.items() if k.startswith("pasaj_") and k != "pasaj_dogrulugu")
        lines.append(f"| {r['eser_id']} | {r['beklenen']} | {r['pasaj']} | {dist} | {r['ortalama_olasilik_tahmini']} |")
    (REPORTS / "kesif.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main() -> int:
    ds = load_dataset(DATA_DIR, CAP, SEED)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ConvergenceWarning)
        warnings.filterwarnings("ignore", message=".*least populated class.*")
        agg = aggregation_table(oof_proba(ds.df))
        ext = external_table(ds.df)
    write(agg, ext)
    print(agg.to_string(index=False, float_format=lambda v: f"{v:.3f}"))
    print(ext.to_string(index=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
