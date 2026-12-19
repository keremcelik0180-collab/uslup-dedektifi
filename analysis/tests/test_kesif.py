import pandas as pd

from uslup.kesif import aggregate


def test_aggregate_averages_k_passages_of_same_work_and_drops_partial_chunk():
    labels = ["A", "B"]
    proba = pd.DataFrame({
        "model": "lr", "eser_id": "e1", "yazar": "y", "gercek": "A",
        "pasaj_id": ["e1-0003", "e1-0001", "e1-0002"],
        "A": [0.9, 0.2, 0.4], "B": [0.1, 0.8, 0.6],
    })
    # sıralı: 0001 (0.2), 0002 (0.4) → ortalama A 0.3 → B; 0003 eksik grup, atılır
    out = aggregate(proba, 2, labels)
    assert out["tahmin"].tolist() == ["B"]
    assert len(aggregate(proba, 1, labels)) == 3
