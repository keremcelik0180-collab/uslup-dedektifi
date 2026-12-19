"""Sızıntı testleri (CLAUDE.md: silinmez)."""

import pandas as pd
import pytest
from sklearn.model_selection import LeaveOneGroupOut

from uslup.evaluate import LeakageError, check_disjoint, fold_lexicon, load_dataset


def _df(rows):
    return pd.DataFrame(rows, columns=["yazar", "eser_id"])


def test_check_disjoint_rejects_shared_author_or_work():
    check_disjoint(_df([("a", "w1")]), _df([("b", "w2")]))
    with pytest.raises(LeakageError, match="yazar"):
        check_disjoint(_df([("a", "w1")]), _df([("a", "w2")]))
    with pytest.raises(LeakageError, match="eser_id"):
        check_disjoint(_df([("a", "w1")]), _df([("b", "w1")]))


def test_leave_one_author_out_never_shares_author_or_work():
    df = _df([("a", "w1"), ("a", "w2"), ("b", "w3"), ("c", "w4"), ("c", "w4")])
    for tr, te in LeaveOneGroupOut().split(df, groups=df["yazar"]):
        check_disjoint(df.iloc[tr], df.iloc[te])
        assert df.iloc[te]["yazar"].nunique() == 1


def test_fold_lexicon_only_uses_training_works():
    entries = {"lâkin": "arapça", "kitap": "arapça", "pencere": "farsça", "yabani": "diğer"}
    prov = {"lâkin": {"test_eser"}, "kitap": {"egitim1", "test_eser"}, "pencere": {"egitim2"}}
    lex = fold_lexicon(entries, prov, {"egitim1", "egitim2"})
    assert lex == {"kitap": "arapça", "pencere": "farsça"}  # yalnız test eserinden gelen ve kaynaksız atılır


def test_load_dataset_caps_authors_and_drops_single_author_periods(tmp_path):
    rows = []
    for author, period, n in [("a", "P", 10), ("b", "P", 3), ("c", "Q", 4), ("d", "Q", 2), ("e", "R", 5)]:
        rows += [{"pasaj_id": f"{author}-{i}", "eser_id": f"{author}_w", "yazar": author, "dönem": period,
                  "paragraf": "metin", "f": 1.0} for i in range(n)]
    df = pd.DataFrame(rows)
    (tmp_path / "yerel").mkdir()
    df.drop(columns=["paragraf"]).to_csv(tmp_path / "yerel" / "ozellikler.csv", index=False)
    df[["pasaj_id", "paragraf"]].to_csv(tmp_path / "yerel" / "corpus_tam.csv", index=False)
    ds = load_dataset(tmp_path, cap=4, seed=1)
    counts = ds.df.groupby("yazar").size().to_dict()
    assert counts == {"a": 4, "b": 3, "c": 4, "d": 2}
    assert ds.excluded == ["R: yalnız 1 yazar (en az 2 gerekli)"]
    # aynı tohum → aynı örnek
    assert ds.df["pasaj_id"].tolist() == load_dataset(tmp_path, cap=4, seed=1).df["pasaj_id"].tolist()


# --- edisyon tahmini (Faz B-3) ---

def test_edition_group_mapping():
    from uslup.edition import edition_group
    assert edition_group("pdf", "Yapı Kredi Yayınları 2023") == "YKY"
    assert edition_group("pdf", "Can Yayınları 2019 (Can Miras)") == "Can"
    assert edition_group("docx", "Can Yayınları") == "YZ çevrimyazısı"
    assert edition_group("pdf_ocr", "Kültür Bakanlığı") == "OCR tarama"
    assert edition_group("elle", "YZ çevrimyazısı (Claude Opus 5.5), Servet-i Fünun") == "YZ çevrimyazısı"
    assert edition_group("pdf", "Bilinmeyen Yayınevi") == "diğer yayınevi"


def test_period_residuals_use_training_means_only():
    from uslup.edition import period_residuals
    train = pd.DataFrame({"dönem": ["A", "A", "B"], "f": [1.0, 3.0, 10.0]})
    test = pd.DataFrame({"dönem": ["A", "B"], "f": [100.0, 100.0]})
    rtr, rte = period_residuals(train, test, ["f"])
    assert rtr["f"].tolist() == [-1.0, 1.0, 0.0]
    assert rte["f"].tolist() == [98.0, 90.0]  # test değerleri ortalamaya karışmaz
    with pytest.raises(ValueError):
        period_residuals(train, pd.DataFrame({"dönem": ["C"], "f": [1.0]}), ["f"])
    pool = pd.DataFrame({"dönem": ["A", "B", "B"], "f": [0.0, 4.0, 6.0]})
    _, rte = period_residuals(train.iloc[:2], test, ["f"], pool=pool)  # B eğitimde yok ama havuzda var
    assert rte["f"].tolist() == [100.0, 95.0]


def test_edition_summary_has_majority_baseline_and_minority_recall():
    from uslup.edition import summarize_edition
    p = pd.DataFrame({"varyant": ["ham"] * 4, "yazar": ["a", "a", "b", "c"], "dönem": ["X"] * 4,
                      "gercek": ["K", "K", "K", "M"], "tahmin": ["K", "K", "K", "K"], "pasaj_id": list("1234")})
    ozet, yazar = summarize_edition(p)
    assert ozet["varyant"].tolist() == ["cogunluk", "ham"]
    assert ozet.loc[1, "duyarlilik_M"] == 0.0 and ozet.loc[1, "yazar_oylama_dogru"] == "2/3"
    assert set(yazar["varyant"]) == {"ham"}


def test_edition_summary_empty_when_nothing_testable():
    from uslup.edition import edition_group, summarize_edition
    ozet, yazar = summarize_edition(pd.DataFrame())
    assert ozet.empty and yazar.empty
    assert edition_group("pdf", "Türk Dil Kurumu 2024 (e-kitap)") == "TDK"


def test_chance_macro_f1():
    from uslup.evaluate import chance_macro_f1
    assert abs(chance_macro_f1(pd.Series(["a", "b", "c"] * 5)) - 1 / 3) < 1e-12
    # dengesiz: p=(0.5, 0.25, 0.25), K=3 → F1 = 2pq/(p+q), q=1/3
    q = 1 / 3
    exp = (2 * .5 * q / (.5 + q) + 2 * 2 * .25 * q / (.25 + q)) / 3
    assert abs(chance_macro_f1(pd.Series(["a", "a", "b", "c"])) - exp) < 1e-12


def test_ablation_feature_sets_exist():
    from uslup.evaluate import IZAFET_FEATURES, SEPARABLE_FEATURES
    from uslup.features import feature_ids
    assert set(IZAFET_FEATURES + SEPARABLE_FEATURES) <= set(feature_ids())


def test_bootstrap_f1_sayimlari_sklearn_ile_ayni():
    import numpy as np
    import pandas as pd

    from uslup.evaluate import _class_counts, _macro_f1_from_counts, macro_f1

    rng = np.random.default_rng(0)
    labels = ["A", "B", "C"]
    for _ in range(200):
        n = int(rng.integers(1, 30))
        pred = pd.DataFrame({"gercek": rng.choice(labels, n), "tahmin": rng.choice(labels[:2], n)})
        assert abs(_macro_f1_from_counts(_class_counts(pred, labels)) - macro_f1(pred, labels)) < 1e-12


def test_top_contributions_belirleyici_ozelligi_bulur():
    import numpy as np
    import pandas as pd

    from uslup.evaluate import feature_model, top_contributions

    rng = np.random.default_rng(1)
    n = 90
    y = np.repeat(["A", "B", "C"], n // 3)
    x = pd.DataFrame(rng.normal(size=(n, 4)), columns=["g1", "g2", "g3", "isaret"])
    x["isaret"] += np.select([y == "A", y == "B"], [-4.0, 0.0], 4.0)
    model = feature_model(0).fit(x, y, groups=np.arange(n) % 6)
    pred = model.predict(x)
    why = top_contributions(model, x, pred)
    assert all(len(w.split(";")) == 3 for w in why)
    ends = [w.split(";")[0] for w, p in zip(why, pred, strict=True) if p != "B"]
    assert sum(e == "isaret" for e in ends) / len(ends) > 0.9
