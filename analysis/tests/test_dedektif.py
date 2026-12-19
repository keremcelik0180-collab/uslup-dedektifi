"""Yayımlanan Dedektif verisi (models/dedektif_v1.json): pasajlar derlem dışı, model yazarı görmemiş."""
import json

import pandas as pd

from uslup.dedektif import OUT, SOURCES
from uslup.features import feature_ids
from uslup.paths import REPO_ROOT


def test_dedektif_passages_are_outside_corpus_and_complete():
    data = json.loads(OUT.read_text(encoding="utf-8"))
    corpus_works = set(pd.read_csv(REPO_ROOT / "reports" / "derlem_ozeti.csv", dtype=str)["eser"])
    corpus_authors = set(pd.read_csv(REPO_ROOT / "reports" / "derlem_ozeti.csv", dtype=str)["yazar"])
    ids = set(feature_ids())
    for p in data["pasajlar"]:
        eser = p["id"].rsplit("-", 1)[0]
        assert eser in SOURCES and p["eser"] not in corpus_works
        excluded = SOURCES[eser][0]
        assert p["yazar"] not in corpus_authors or p["yazar"] == excluded
        assert p["dogru_donem"] in {"Millî Edebiyat", "Servet-i Fünun"}
        assert len(p["model"]["gerekceler"]) == 3 and {g["id"] for g in p["model"]["gerekceler"]} <= ids
        assert abs(sum(p["model"]["olasiliklar"].values()) - 1) < 1e-9
        assert "hiçbir metni eğitimde görmedi" in p["model"]["aciklama"]
