"""Aşama 3 — yazara göre gruplu (leave-one-author-out) değerlendirme.

    python -m uslup.evaluate [--tavan 60] [--tohum 2027] [--bootstrap 2000]

Kırmızı çizgiler (CLAUDE.md) ve burada nasıl sağlandıkları:
- Aynı yazar/eser hem eğitimde hem testte olamaz → `check_disjoint` her katmanda çalışır (assert değil,
  `python -O` ile de kapanmayan istisna).
- Ölçekleyici, TF-IDF sözlüğü ve hiperparametre seçimi yalnız eğitim katmanında: her şey `Pipeline` içinde,
  `GridSearchCV` iç döngüsü eğitim yazarları üzerinde gruplu (`GroupKFold`).
- Köken sözlüğü her katmanda **yalnız eğitim eserlerinden gelen adaylarla** yeniden kurulur
  (`fold_lexicon`); test eserinin sık kelimeleri sözlüğe sızmaz.
- Yazar başına pasaj tavanı (tohumlu örnekleme) + `class_weight="balanced"`: üretken yazar sonucu domine etmez.
- Yalnız ≥ 2 yazarlı dönemler değerlendirilir: tek yazarlı dönemin yazarı dışarıda kalınca eğitimde o dönem
  hiç olmaz, tahmin imkânsız. Dışlananlar raporda yazılır.

Belirsizlik: her test katmanında tek yazar (tek sınıf) olduğundan katman başına makro-F1 anlamsızdır. Tahminler
birleştirilip makro-F1 hesaplanır; güven aralığı **yazarlar yeniden örneklenerek** (küme bootstrap) verilir.
"""

from __future__ import annotations

import argparse
import csv
import json
import warnings
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.exceptions import ConvergenceWarning
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import GridSearchCV, GroupKFold, LeaveOneGroupOut
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from .features import feature_ids, origin_features, origin_lexicon
from .paths import DATA_DIR, REPO_ROOT

REPORTS = REPO_ROOT / "reports"
ORIGIN_FEATURES = ("koken_ar_fa", "koken_diger")
PUNCT_PREFIX = "p_"
# Baskının yazım tercihine bağlı özellikler: tireli izafet ve ayrı/bitişik yazılabilen ek-fiil ve edat
# ("başlamış idi" / "başlamıştı", "rüzgâr ile" / "rüzgârla"). İlki PLAN Faz B-3'te önceden planlandı;
# ek-fiil/edat grubu Araba Sevdası Can ↔ Özgür karşılaştırmasından SONRA eklendi (raporda böyle işaretli).
IZAFET_FEATURES = ("ek_izafet",)
SEPARABLE_FEATURES = ("fw_idi", "fw_imis", "fw_ise", "fw_iken", "fw_ile")


class LeakageError(RuntimeError):
    """Aynı yazar ya da eser hem eğitimde hem testte."""


def check_disjoint(train: pd.DataFrame, test: pd.DataFrame) -> None:
    for col in ("yazar", "eser_id"):
        both = set(train[col]) & set(test[col])
        if both:
            raise LeakageError(f"{col} hem eğitimde hem testte: {sorted(both)}")


# --- köken sözlüğü, katman başına -------------------------------------------------------------

def lexicon_provenance(data_dir: Path = DATA_DIR) -> dict[str, set[str]]:
    """Sözlük kelimesi → onu aday yapan eserler (adaylar + gövde tahminleri)."""
    prov: dict[str, set[str]] = {}
    for name, key in (("koken_adaylar.csv", "kelime"), ("koken_govdeler.csv", "govde")):
        p = data_dir / name
        if not p.exists():
            continue
        with p.open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                prov.setdefault(r[key], set()).update(r["eserler"].split())
    return prov


def fold_lexicon(entries: dict[str, str], provenance: dict[str, set[str]],
                 train_works: set[str]) -> dict[str, str]:
    """Yalnız en az bir eğitim eserinden aday olmuş kelimeler. Kaynağı bilinmeyen kelime alınmaz."""
    return {w: o for w, o in entries.items() if provenance.get(w, set()) & train_works}


def origin_columns(texts: pd.Series, lexicon: dict[str, str]) -> pd.DataFrame:
    memo: dict[str, str | None] = {}
    rows = [origin_features(t, lexicon, memo=memo) for t in texts]
    return pd.DataFrame(rows, index=texts.index, columns=list(ORIGIN_FEATURES))


# --- veri -------------------------------------------------------------------------------------

@dataclass
class Dataset:
    df: pd.DataFrame            # seçilmiş pasajlar: kimlik sütunları + özellikler + paragraf
    excluded: list[str]         # dışlanan dönemler ve nedeni


def min_two_authors(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Yalnız ≥ 2 yazarlı dönemler (tek yazarlı dönemin yazarı dışarıda kalınca eğitimde o dönem olmaz)."""
    n_auth = df.groupby("dönem")["yazar"].nunique()
    excluded = [f"{d}: yalnız {n} yazar (en az 2 gerekli)" for d, n in n_auth.items() if n < 2]
    return df[df["dönem"].isin(n_auth[n_auth >= 2].index)], excluded


def load_dataset(data_dir: Path, cap: int, seed: int) -> Dataset:
    feats = pd.read_csv(data_dir / "yerel" / "ozellikler.csv", dtype={"pasaj_id": str})
    texts = pd.read_csv(data_dir / "yerel" / "corpus_tam.csv", dtype=str, usecols=["pasaj_id", "paragraf"])
    df = feats.merge(texts, on="pasaj_id", how="inner", validate="one_to_one")
    if len(df) != len(feats):
        raise ValueError("ozellikler.csv ile corpus_tam.csv eşleşmiyor: önce `features derlem` çalıştırın")
    df, excluded = min_two_authors(df)
    rng = np.random.default_rng(seed)
    parts = []
    for _, g in df.groupby("yazar", sort=True):
        if len(g) > cap:
            g = g.iloc[np.sort(rng.choice(len(g), size=cap, replace=False))]
        parts.append(g)
    return Dataset(pd.concat(parts).reset_index(drop=True), excluded)


# --- modeller ---------------------------------------------------------------------------------

def feature_model(seed: int) -> GridSearchCV:
    pipe = Pipeline([("olcek", StandardScaler()),
                     ("lr", LogisticRegression(class_weight="balanced", max_iter=5000))])
    return GridSearchCV(pipe, {"lr__C": [0.01, 0.1, 1.0, 10.0]}, scoring="f1_macro", cv=GroupKFold(3), n_jobs=-1)


def tree_model(seed: int) -> GridSearchCV:
    tree = DecisionTreeClassifier(class_weight="balanced", random_state=seed)
    return GridSearchCV(tree, {"max_depth": [2, 3, 4, 6]}, scoring="f1_macro", cv=GroupKFold(3), n_jobs=-1)


def char_model(seed: int) -> GridSearchCV:
    pipe = Pipeline([("tfidf", TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4), min_df=2,
                                               sublinear_tf=True)),
                     ("lr", LogisticRegression(class_weight="balanced", max_iter=5000))])
    return GridSearchCV(pipe, {"lr__C": [0.1, 1.0, 10.0]}, scoring="f1_macro", cv=GroupKFold(3), n_jobs=-1)


MODELS = {
    "cogunluk": "Çoğunluk sınıfı (taban çizgisi)",
    "lr": "Lojistik regresyon, 55 açıklanabilir özellik",
    "lr_noktalamasiz": "Lojistik regresyon, noktalama özellikleri çıkarılmış (edisyon ablation'ı)",
    "lr_izafetsiz": "Lojistik regresyon, tireli izafet sayımı çıkarılmış (yazım ablation'ı; şapka zaten sayılmıyor)",
    "lr_baskiya_duyarsiz": "Lojistik regresyon; noktalama, izafet ve ayrı/bitişik yazılabilen idi/imiş/ise/iken/ile "
                           "çıkarılmış (SONRADAN EKLENDİ: Can ↔ Özgür bulgusu üzerine)",
    "agac": "Karar ağacı, 55 özellik",
    "karakter": "Karakter 2–4-gram TF-IDF + lojistik regresyon",
}


def top_contributions(model: GridSearchCV, x: pd.DataFrame, pred: np.ndarray, k: int = 3) -> list[str]:
    """Faz B-4: her tahmin için katkısı en büyük k özellik (standartlaştırılmış değer × tahmin edilen sınıfın
    katsayısı), ";" ile. Web'deki gerekçe cümlelerinin kaynağı."""
    pipe = model.best_estimator_
    z = pipe.named_steps["olcek"].transform(x)
    lr = pipe.named_steps["lr"]
    classes = list(lr.classes_)
    if len(classes) == 2:  # ikili LR tek katsayı satırı tutar (ikinci sınıf yönünde)
        coefs = np.array([lr.coef_[0] if p == classes[1] else -lr.coef_[0] for p in pred])
    else:
        coefs = lr.coef_[[classes.index(p) for p in pred]]
    cols = np.asarray(x.columns)
    return [";".join(cols[np.argsort(-c, kind="stable")[:k]]) for c in z * coefs]


def run_folds(ds: Dataset, seed: int) -> pd.DataFrame:
    df = ds.df
    ids = list(feature_ids())
    no_punct = [c for c in ids if not c.startswith(PUNCT_PREFIX)]
    no_izafet = [c for c in ids if c not in IZAFET_FEATURES]
    robust = [c for c in no_punct if c not in IZAFET_FEATURES + SEPARABLE_FEATURES]
    entries, prov = origin_lexicon(), lexicon_provenance()
    preds = []
    for train_idx, test_idx in LeaveOneGroupOut().split(df, groups=df["yazar"]):
        train, test = df.iloc[train_idx].copy(), df.iloc[test_idx].copy()
        check_disjoint(train, test)
        lex = fold_lexicon(entries, prov, set(train["eser_id"]))
        for part in (train, test):
            part[list(ORIGIN_FEATURES)] = origin_columns(part["paragraf"], lex)
        y, g = train["dönem"].to_numpy(), train["yazar"].to_numpy()
        fitted = {
            "cogunluk": (DummyClassifier(strategy="most_frequent").fit(train[ids], y), ids),
            "lr": (feature_model(seed).fit(train[ids], y, groups=g), ids),
            "lr_noktalamasiz": (feature_model(seed).fit(train[no_punct], y, groups=g), no_punct),
            "lr_izafetsiz": (feature_model(seed).fit(train[no_izafet], y, groups=g), no_izafet),
            "lr_baskiya_duyarsiz": (feature_model(seed).fit(train[robust], y, groups=g), robust),
            "agac": (tree_model(seed).fit(train[ids], y, groups=g), ids),
            "karakter": (char_model(seed).fit(train["paragraf"], y, groups=g), "paragraf"),
        }
        for name, (model, cols) in fitted.items():
            p = model.predict(test[cols])
            why = top_contributions(model, test[cols], p) if name == "lr" else [""] * len(p)
            preds.append(pd.DataFrame({
                "pasaj_id": test["pasaj_id"].to_numpy(), "yazar": test["yazar"].to_numpy(),
                "eser_id": test["eser_id"].to_numpy(), "gercek": test["dönem"].to_numpy(),
                "model": name, "tahmin": p,
                "secilen": json.dumps(getattr(model, "best_params_", {}), ensure_ascii=False),
                "sozluk_boyutu": len(lex), "gerekce": why,
            }))
    return pd.concat(preds, ignore_index=True)


# --- ölçüler ----------------------------------------------------------------------------------

def macro_f1(pred: pd.DataFrame, labels: list[str]) -> float:
    return float(f1_score(pred["gercek"], pred["tahmin"], labels=labels, average="macro", zero_division=0))


def _class_counts(pred: pd.DataFrame, labels: list[str]) -> np.ndarray:
    """Sınıf başına (tp, fp, fn); yazarlar toplanarak bootstrap'ta F1 her seferinde baştan hesaplanmaz."""
    t, p = pred["gercek"].to_numpy(), pred["tahmin"].to_numpy()
    return np.array([[np.sum((t == c) & (p == c)), np.sum((t != c) & (p == c)), np.sum((t == c) & (p != c))]
                     for c in labels])


def _macro_f1_from_counts(counts: np.ndarray) -> float:
    """`macro_f1` ile aynı (sklearn, zero_division=0): F1 = 2tp / (2tp + fp + fn)."""
    tp, fp, fn = counts.T
    denom = 2 * tp + fp + fn
    return float(np.mean(np.divide(2 * tp, denom, out=np.zeros(len(tp)), where=denom > 0)))


def author_bootstrap(pred: pd.DataFrame, labels: list[str], reps: int, seed: int) -> tuple[float, float]:
    """Yazarları yerine koyarak yeniden örnekle (dönem içinde), makro-F1'in %95 aralığı."""
    rng = np.random.default_rng(seed)
    by_period = {d: sorted(g["yazar"].unique()) for d, g in pred.groupby("gercek")}
    counts = {a: _class_counts(g, labels) for a, g in pred.groupby("yazar")}
    vals = []
    for _ in range(reps):
        chosen = [a for authors in by_period.values() for a in rng.choice(authors, size=len(authors))]
        vals.append(_macro_f1_from_counts(sum(counts[a] for a in chosen)))
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return float(lo), float(hi)


def author_vote(pred: pd.DataFrame) -> pd.DataFrame:
    """Yazar düzeyi: yazarın pasajlarında en çok tahmin edilen dönem."""
    rows = []
    for (model, author), g in pred.groupby(["model", "yazar"], sort=True):
        vote = g["tahmin"].value_counts().idxmax()
        rows.append({"model": model, "yazar": author, "gercek": g["gercek"].iloc[0], "oy": vote,
                     "dogru": vote == g["gercek"].iloc[0], "pasaj_dogrulugu": (g["tahmin"] == g["gercek"]).mean(),
                     "pasaj": len(g)})
    return pd.DataFrame(rows)


def summarize(pred: pd.DataFrame, reps: int, seed: int) -> pd.DataFrame:
    labels = sorted(pred["gercek"].unique())
    votes = author_vote(pred)
    rows = []
    for name in MODELS:
        p = pred[pred["model"] == name]
        lo, hi = author_bootstrap(p, labels, reps, seed)
        per_author = p.assign(d=p["tahmin"] == p["gercek"]).groupby("yazar")["d"].mean()
        v = votes[votes["model"] == name]
        rows.append({"model": name, "açıklama": MODELS[name], "makro_f1": macro_f1(p, labels),
                     "f1_alt_%95": lo, "f1_ust_%95": hi, "dogruluk": accuracy_score(p["gercek"], p["tahmin"]),
                     "yazar_dogrulugu_ort": per_author.mean(), "yazar_dogrulugu_std": per_author.std(ddof=1),
                     "yazar_oylama_dogru": f"{int(v['dogru'].sum())}/{len(v)}"})
    first = pred[pred["model"] == next(iter(MODELS))]
    rows.append({"model": "sans", "açıklama": "Rastgele (eşit olasılıklı) tahminin beklenen makro-F1'i; sınıf payları "
                 "gerçek dağılımdan", "makro_f1": chance_macro_f1(first["gercek"]),
                 "dogruluk": 1 / len(labels)})
    return pd.DataFrame(rows)


def chance_macro_f1(y_true: pd.Series) -> float:
    """K sınıfa eşit olasılıkla rastgele tahmin: sınıf c için duyarlılık 1/K, kesinlik p_c (sınıfın payı)
    → beklenen F1_c = 2·p_c·(1/K) / (p_c + 1/K); makro-F1 bunların ortalaması.

    Yazar dışarıda doğrulamada çoğunluk sınıfı tabanı yapısal olarak yanıltıcıdır (eğitimdeki en kalabalık sınıf
    çoğu zaman test yazarının sınıfı değildir), bu yüzden şans düzeyi ayrıca verilir."""
    p = y_true.value_counts(normalize=True)
    k = len(p)
    return float(np.mean([2 * pc * (1 / k) / (pc + 1 / k) for pc in p]))


def final_model(ds: Dataset, seed: int) -> tuple[GridSearchCV, pd.DataFrame, dict[str, str]]:
    """Tüm (seçilmiş) veride eğitilmiş ana LR; döner: model, köken sütunları yeniden hesaplanmış veri, sözlük."""
    df = ds.df.copy()
    ids = list(feature_ids())
    lex = fold_lexicon(origin_lexicon(), lexicon_provenance(), set(df["eser_id"]))
    df[list(ORIGIN_FEATURES)] = origin_columns(df["paragraf"], lex)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ConvergenceWarning)
        gs = feature_model(seed).fit(df[ids], df["dönem"], groups=df["yazar"])
    return gs, df, lex


def final_coefficients(ds: Dataset, seed: int) -> pd.DataFrame:
    """Tüm (seçilmiş) veride eğitilmiş LR'nin standartlaştırılmış katsayıları — yalnız yorum için, skor değil."""
    ids = list(feature_ids())
    gs = final_model(ds, seed)[0]
    lr = gs.best_estimator_.named_steps["lr"]
    coef = pd.DataFrame(lr.coef_, index=lr.classes_, columns=ids).T
    coef["en_buyuk_mutlak"] = coef.abs().max(axis=1)
    return coef.sort_values("en_buyuk_mutlak", ascending=False)


def write_reports(ds: Dataset, pred: pd.DataFrame, summary: pd.DataFrame, coef: pd.DataFrame,
                  args: argparse.Namespace, edition: dict | None = None, pairs: list[dict] | None = None,
                  sens: pd.DataFrame | None = None, figures: list[Path] | None = None) -> Path:
    REPORTS.mkdir(exist_ok=True)
    labels = sorted(pred["gercek"].unique())
    pred.to_csv(REPORTS / "degerlendirme_tahminler.csv", index=False, encoding="utf-8", lineterminator="\n")
    summary.to_csv(REPORTS / "degerlendirme_ozet.csv", index=False, encoding="utf-8", lineterminator="\n",
                   float_format="%.4f")
    votes = author_vote(pred)
    votes.to_csv(REPORTS / "degerlendirme_yazar.csv", index=False, encoding="utf-8", lineterminator="\n",
                 float_format="%.4f")
    coef.to_csv(REPORTS / "lr_katsayilar.csv", encoding="utf-8", lineterminator="\n", float_format="%.4f")

    lr = pred[pred["model"] == "lr"]
    cm = pd.DataFrame(confusion_matrix(lr["gercek"], lr["tahmin"], labels=labels),
                      index=[f"gerçek: {x}" for x in labels], columns=labels)
    counts = ds.df.groupby(["dönem", "yazar"]).size().rename("pasaj").reset_index()

    def md(df: pd.DataFrame, floatfmt: str = ".3f") -> str:
        cols = list(df.columns)
        out = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
        for _, r in df.iterrows():
            out.append("| " + " | ".join(format(v, floatfmt) if isinstance(v, float) else str(v)
                                         for v in r) + " |")
        return "\n".join(out)

    s = summary.drop(columns=["açıklama"]).astype(object).where(summary.drop(columns=["açıklama"]).notna(), "—")
    lines = [
        "# Değerlendirme raporu (otomatik üretildi: `python -m uslup.evaluate`)", "",
        f"Bölme: yazar dışarıda (leave-one-author-out), {pred['yazar'].nunique()} katman. "
        f"Yazar başına en çok {args.tavan} pasaj, tohum {args.tohum}. "
        f"Güven aralığı: yazarların küme bootstrap'ı ({args.bootstrap} tekrar).", "",
        "**Dışlanan dönemler:** " + ("; ".join(ds.excluded) if ds.excluded else "yok"), "",
        "## Kullanılan pasajlar", "", md(counts), "",
        "## Modeller", "", "\n".join(f"- `{k}`: {v}" for k, v in MODELS.items()), "",
        "## Sonuçlar (pasaj düzeyi; yazar oylaması ayrı sütunda)", "", md(s), "",
        "## Karışıklık matrisi — `lr`", "", md(cm.reset_index().rename(columns={"index": ""})), "",
        "## Yazar başına — `lr`", "",
        md(votes[votes["model"] == "lr"].drop(columns=["model"])), "",
        "## En etkili 12 özellik (tüm veride LR, standartlaştırılmış katsayı; yorum içindir, skor değildir)", "",
        md(coef.head(12).reset_index().rename(columns={"index": "özellik"})), "",
    ]
    lines += _reason_section(lr, md)
    if sens is not None:
        sens.to_csv(REPORTS / "duyarlilik.csv", index=False, encoding="utf-8", lineterminator="\n",
                    float_format="%.4f")
        lines += ["## İkinci soru ve duyarlılık (Faz B-2, B-3; ana LR)", "",
                  "\n".join(f"- `{r.analiz}`: {r.açıklama}" for r in sens.itertuples()), "",
                  md(sens.drop(columns=["açıklama"])), ""]
    if figures:
        lines += ["## Şekiller", "", "\n".join(f"- `reports/{f.relative_to(REPORTS).as_posix()}`" for f in figures), ""]
    if edition is not None:
        lines += _edition_section(edition, md)
    for pr in pairs or []:
        lines += _pair_section(pr, md)
    out = REPORTS / "degerlendirme.md"
    out.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return out


def _reason_section(lr: pd.DataFrame, md) -> list[str]:
    """Tahmin edilen döneme göre gerekçe listesinde (ilk 3) en sık geçen özellikler."""
    ex = lr.assign(ozellik=lr["gerekce"].str.split(";")).explode("ozellik")
    top = (ex.groupby("tahmin")["ozellik"].value_counts().groupby(level=0).head(5)
           .rename("pasaj").reset_index())
    return ["## Tahmin gerekçeleri (Faz B-4)", "",
            "Her LR tahmininde katkısı en büyük 3 özellik (standartlaştırılmış değer × tahmin edilen dönemin "
            "katsayısı; katman modeliyle) `degerlendirme_tahminler.csv` `gerekce` sütununda. Tahmin edilen döneme "
            "göre en sık geçen 5 özellik:", "", md(top), ""]


def _edition_section(ed: dict, md) -> list[str]:
    for name in ("ozet", "yazar"):
        ed[name].to_csv(REPORTS / f"edisyon_{name}.csv", index=False, encoding="utf-8", lineterminator="\n",
                        float_format="%.4f")
    return [
        "## Şişirme kontrolü — edisyon tahmini (Faz B-3)", "",
        "Aynı 55 özellikle, yazar dışarıda, pasajın **edisyon grubu** tahmin edildi (`uslup/edition.py`). "
        "`ham`: özellikler olduğu gibi (dönemle karışık). `donem_artigi`: her özellikten pasajın döneminin eğitim "
        "ortalaması çıkarıldı; burada şansın belirgin üstü = dönemden bağımsız edisyon izi = **uyarı**.", "",
        "Edisyon × dönem (pasaj sayısı, değerlendirmedeki pasajlar):", "", md(ed["capraz"].reset_index()), "",
        "**Sınanamayan gruplar** (yazar dışarıda doğrulama için en az 2 yazar gerekli): "
        + ("; ".join(ed["atlanan"]) or "yok"), "",
    ] + ([md(ed["ozet"]), "", md(ed["yazar"]), ""] if not ed["ozet"].empty else
         ["**Sınanabilir edisyon grubu yok** (en az 2 yazarlı en az 2 grup gerekli); deney bu derlemde yapılamıyor.", ""])


# Aynı eserin iki baskısı: (A eser_id, B eser_id). A derlem dışı olabilir (yinelenmesin diye `dışla`).
EDITION_PAIRS = (("eylul", "eylul_tdk"), ("araba_sevdasi", "araba_sevdasi_ozgur"))


def run_edition_pair(ds: Dataset, seed: int, a_id: str, b_id: str) -> dict | None:
    from .edition_pair import align, feature_differences, load_pair, pair_features, paired_passages

    works = pd.read_csv(DATA_DIR / "works.csv", dtype=str, keep_default_na=False).set_index("eser_id")
    paths = [DATA_DIR / ("yerel" if works.loc[e, "paylaşım"] == "yerel" else "") / "processed" / f"{e}.txt"
             for e in (a_id, b_id)]
    if not all(x.exists() for x in paths):
        return None
    a_text, b_text = load_pair(*paths)
    al = align(a_text, b_text)
    pairs = paired_passages(a_text, b_text, al)
    ids = list(feature_ids())
    author_id = works.loc[b_id, "yazar_id"]
    same_author = set(works.index[works["yazar_id"] == author_id])
    train = ds.df[~ds.df["eser_id"].isin(same_author)].copy()   # yazarın hiçbir eseri eğitime girmez
    lex = fold_lexicon(origin_lexicon(), lexicon_provenance(), set(train["eser_id"]))
    train[list(ORIGIN_FEATURES)] = origin_columns(train["paragraf"], lex)
    fa, fb = pair_features(pairs, lex)
    model = feature_model(seed).fit(train[ids], train["dönem"], groups=train["yazar"])
    pa, pb = model.predict(fa[ids]), model.predict(fb[ids])
    names = (f"{a_id} ({_short_edition(works.loc[a_id, 'edisyon'])})",
             f"{b_id} ({_short_edition(works.loc[b_id, 'edisyon'])})")
    diffs = feature_differences(fa[ids], fb[ids], ds.df[ids].std(ddof=1), *names)
    n_changed = sum(max(len(x.split()), len(y.split())) for kind, x, y in al.changes)
    preds = pd.DataFrame({"pasaj": range(1, len(pairs) + 1), names[0]: pa, names[1]: pb, "ayni": pa == pb})
    return {"etiket": b_id, "adlar": names, "gercek": ds.df.loc[ds.df["eser_id"] == b_id, "dönem"].iloc[0]
            if (ds.df["eser_id"] == b_id).any() else "",
            "a_kelime": len(al.a), "degisen_kelime": n_changed, "degisiklikler": al.changes,
            "pasaj": len(pairs), "farklar": diffs, "tahminler": preds}


def _short_edition(edisyon: str) -> str:
    return edisyon.split(",")[0].split("(")[0].strip()


def _pair_section(pr: dict, md) -> list[str]:
    a, b = pr["adlar"]
    preds = pr["tahminler"]
    counts = pd.DataFrame({a: preds[a].value_counts(), b: preds[b].value_counts()}).fillna(0).astype(int)
    diffs = pr["farklar"]
    tag = pr["etiket"]
    diffs.to_csv(REPORTS / f"edisyon_cift_{tag}_ozellik.csv", encoding="utf-8", lineterminator="\n", float_format="%.4f")
    preds.to_csv(REPORTS / f"edisyon_cift_{tag}_tahmin.csv", index=False, encoding="utf-8", lineterminator="\n")
    ch = pd.DataFrame(pr["degisiklikler"], columns=["tür", a, b])
    ch.to_csv(REPORTS / f"edisyon_cift_{tag}_degisiklikler.csv", index=False, encoding="utf-8", lineterminator="\n")
    return [
        "## Şişirme kontrolü — aynı metnin iki baskısı (Faz B-3)", "",
        f"`{a}` ↔ `{b}`: aynı sayfalar kelime düzeyinde hizalandı (`uslup/edition_pair.py`). "
        f"A: {pr['a_kelime']} kelime; farklı kelime grubu: {len(ch)} "
        f"(yaklaşık {pr['degisen_kelime']} kelime, %{100 * pr['degisen_kelime'] / pr['a_kelime']:.1f}). "
        f"Ayrıntı: `reports/edisyon_cift_{tag}_degisiklikler.csv`.", "",
        "İlk 15 değişiklik:", "", md(ch.head(15)), "",
        f"**Özellik farkı** ({pr['pasaj']} eşli pasaj; etki = ortalama eşli fark / derlem pasajları arası standart "
        "sapma; |etki| ≥ 0,5 = baskı farkı pasajlar arası olağan farkın yarısı kadar):", "",
        md(diffs.drop(columns=["mutlak_etki"]).head(12).reset_index().rename(columns={"index": "özellik"})), "",
        f"**Dönem tahmini** (ana LR, yazarın eserleri eğitim dışı; gerçek dönem: {pr['gercek']}). "
        f"İki baskıda aynı tahmin: {int(preds['ayni'].sum())}/{len(preds)} pasaj.", "",
        md(counts.reset_index().rename(columns={"index": "tahmin"})), "",
    ]


def run_edition_check(ds: Dataset) -> dict:
    from .edition import edition_group, run_edition, summarize_edition

    works = pd.read_csv(DATA_DIR / "works.csv", dtype=str, keep_default_na=False)
    ed_map = {r.eser_id: edition_group(r.kaynak, r.edisyon) for r in works.itertuples()}
    cross = pd.crosstab(ds.df["eser_id"].map(ed_map).rename("edisyon"), ds.df["dönem"])
    pred, skipped = run_edition(ds.df, works)
    ozet, yazar = summarize_edition(pred)
    return {"capraz": cross, "atlanan": skipped, "ozet": ozet, "yazar": yazar}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m uslup.evaluate")
    ap.add_argument("--tavan", type=int, default=60, help="yazar başına en çok pasaj")
    ap.add_argument("--tohum", type=int, default=2027)
    ap.add_argument("--bootstrap", type=int, default=2000)
    args = ap.parse_args(argv)
    ds = load_dataset(DATA_DIR, args.tavan, args.tohum)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ConvergenceWarning)
        warnings.filterwarnings("ignore", message=".*least populated class.*")
        pred = run_folds(ds, args.tohum)
    summary = summarize(pred, args.bootstrap, args.tohum)
    coef = final_coefficients(ds, args.tohum)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ConvergenceWarning)
        edition = run_edition_check(ds)
        pairs = [r for r in (run_edition_pair(ds, args.tohum, a, b) for a, b in EDITION_PAIRS) if r]
    from .figures import make_figures
    from .sensitivity import run_sensitivity

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ConvergenceWarning)
        warnings.filterwarnings("ignore", message=".*least populated class.*")
        sens = run_sensitivity(ds, pred, args)
    figures = make_figures(ds, pred, coef, REPORTS / "sekiller")
    out = write_reports(ds, pred, summary, coef, args, edition, pairs, sens, figures)
    print(summary.drop(columns=["açıklama"]).to_string(index=False, float_format=lambda v: f"{v:.3f}"))
    print("edisyon tahmini:")
    print(edition["ozet"].to_string(index=False, float_format=lambda v: f"{v:.3f}")
          if not edition["ozet"].empty else "  sınanabilir edisyon grubu yok")
    print("duyarlılık:")
    print(sens[["analiz", "makro_f1", "f1_alt_%95", "f1_ust_%95", "sans", "yazar_oylama_dogru"]]
          .to_string(index=False, float_format=lambda v: f"{v:.3f}"))
    print(f"rapor -> {out.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
