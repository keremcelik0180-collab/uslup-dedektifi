"""Özellik ve metin kuralı testleri. Elle doğrulanmış girdiler shared/fixtures/ içindedir (TS de aynılarını kullanır)."""

import json
import math

import pytest

from uslup.features import extract, feature_ids, function_words, origin
from uslup.paths import REPO_ROOT
from uslup.text import sentences, tr_lower, words

FIX = REPO_ROOT / "shared" / "fixtures"
TEXT = json.loads((FIX / "metin.json").read_text(encoding="utf-8"))
FEAT = json.loads((FIX / "ozellikler.json").read_text(encoding="utf-8"))
TOL = 1e-9


@pytest.mark.parametrize("case", TEXT["tr_lower"], ids=lambda c: c["girdi"] or "boş")
def test_tr_lower(case):
    assert tr_lower(case["girdi"]) == case["beklenen"]


@pytest.mark.parametrize("case", TEXT["words"], ids=lambda c: c["girdi"] or "boş")
def test_words(case):
    assert words(case["girdi"]) == case["beklenen"]


@pytest.mark.parametrize("case", TEXT["sentences"], ids=lambda c: c["girdi"] or "boş")
def test_sentences(case):
    assert sentences(case["girdi"]) == case["beklenen"]


@pytest.mark.parametrize("case", FEAT["vakalar"], ids=lambda c: c["ad"])
def test_feature_fixture(case):
    got = extract(case["metin"], lexicon=FEAT["sözlük"])
    assert list(got) == list(feature_ids())
    if "kelime_sayısı" in case:
        assert len(words(case["metin"])) == case["kelime_sayısı"]
    if case.get("sıfır"):
        assert all(v == 0 for v in got.values()), {k: v for k, v in got.items() if v}
    for fid, expected in case.get("beklenen", {}).items():
        assert math.isclose(got[fid], expected, rel_tol=0, abs_tol=TOL), (fid, got[fid], expected)


def test_at_least_30_hand_verified_cases():
    n = sum(len(TEXT[k]) for k in ("tr_lower", "words", "sentences")) + len(FEAT["vakalar"])
    assert n >= 30


def test_every_feature_documented():
    spec = json.loads((REPO_ROOT / "shared" / "features.json").read_text(encoding="utf-8"))
    for f in spec["özellikler"]:
        for field in ("ad", "grup", "birim", "ne_olcer", "edebi_karsilik", "siniri"):
            assert f.get(field), (f["id"], field)
        assert f["grup"] in spec["gruplar"]
    assert len(set(feature_ids())) == len(feature_ids())


def test_function_word_forms_are_normalized_and_disjoint():
    seen = set()
    for fw in function_words():
        assert fw.id.isascii()
        assert not (fw.forms & seen), fw.id
        seen |= fw.forms


def test_snapshot_is_current():
    """Anlık görüntü (TS eşdeğerliği için) güncel Python çıktısıyla aynı olmalı."""
    from uslup.features import SNAPSHOT, build_snapshot

    stored = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    fresh = build_snapshot()
    assert stored["özellikler"] == fresh["özellikler"], "özellik listesi değişti: python -m uslup.features anlik"
    assert len(stored["vakalar"]) == len(fresh["vakalar"])
    for s, f in zip(stored["vakalar"], fresh["vakalar"], strict=False):
        assert s["metin"] == f["metin"]
        for fid in fresh["özellikler"]:
            assert math.isclose(s["çıktı"][fid], f["çıktı"][fid], rel_tol=0, abs_tol=TOL), \
                (s["kaynak"], fid, "python -m uslup.features anlik ile yeniden üret")


def test_origin_prefers_exact_then_longest_stem():
    lex = {"adam": "arapça", "adamakıllı": "türkçe", "kalp": "arapça"}
    assert origin("adamakıllı", lex) == "türkçe"
    assert origin("adamlar", lex) == "arapça"
    assert origin("Kalbimizde", lex) == "arapça"
    assert origin("kal", lex) is None
