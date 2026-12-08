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
