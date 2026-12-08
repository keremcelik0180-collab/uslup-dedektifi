from datetime import date

import pytest
from helpers import author, make_data_dir, work

from uslup.metadata import SchemaError, exclusion_reasons, load_authors, load_works

ON = date(2027, 1, 4)


def _load(tmp_path, authors, works):
    d = make_data_dir(tmp_path, authors, works, {})
    a = load_authors(d / "authors.csv")
    return a, load_works(d / "works.csv", a)


def test_valid_files_load(tmp_path):
    a, w = _load(tmp_path, [author("nk")], [work("e1", "nk")])
    assert a["nk"].olum == 1900
    assert w["e1"].tur == "roman"


@pytest.mark.parametrize("bad", [{"dönem": "Romantizm"}, {"dönem_onay": "belki"}, {"ölüm": "18xx"},
                                 {"dönem": "", "dönem_onay": "evet"}])
def test_invalid_author_values_raise(tmp_path, bad):
    with pytest.raises(SchemaError):
        _load(tmp_path, [author("nk", **bad)], [])


def test_unknown_author_in_works_raises(tmp_path):
    with pytest.raises(SchemaError):
        _load(tmp_path, [author("nk")], [work("e1", "yok")])


def test_duplicate_ids_raise(tmp_path):
    with pytest.raises(SchemaError):
        _load(tmp_path, [author("nk"), author("nk")], [])
    with pytest.raises(SchemaError):
        _load(tmp_path, [author("nk")], [work("e1", "nk"), work("e1", "nk")])


def test_pdf_source_must_be_local(tmp_path):
    with pytest.raises(SchemaError):
        _load(tmp_path, [author("nk")], [work("e1", "nk", kaynak="pdf", paylaşım="açık")])
    _, w = _load(tmp_path, [author("nk")], [work("e1", "nk", kaynak="pdf", paylaşım="yerel")])
    assert w["e1"].paylasim == "yerel"


def test_eligible_work_has_no_reasons(tmp_path):
    a, w = _load(tmp_path, [author("nk")], [work("e1", "nk")])
    assert exclusion_reasons(w["e1"], a["nk"], ON, ("roman",)) == []


@pytest.mark.parametrize("akw, wkw, fragment", [
    ({"ölüm": "1974"}, {}, "telifli"),
    ({"ölüm": ""}, {}, "ölüm yılı yok"),
    ({"ölüm_kaynağı": "doğrulanacak"}, {}, "doğrulanmamış"),
    ({"dönem_onay": "bekliyor"}, {}, "onaylı değil"),
    ({"dönem": "", "dönem_onay": "bekliyor"}, {}, "dönemi belirlenmemiş"),
    ({}, {"sadeleştirilmiş": "bilinmiyor"}, "sadeleştirilmiş"),
    ({}, {"lisans": ""}, "lisans"),
    ({}, {"kaynak_url": ""}, "kaynak_url"),
    ({}, {"tür": "makale"}, "tür kapsam dışı"),
    ({}, {"dışla": "YZ çevrimyazısı hata oranı %1,7"}, "elle dışlandı: YZ"),
])
def test_each_exclusion_rule(tmp_path, akw, wkw, fragment):
    a, w = _load(tmp_path, [author("x", **akw)], [work("e1", "x", **wkw)])
    reasons = exclusion_reasons(w["e1"], a["x"], ON, ("roman",))
    assert any(fragment in r for r in reasons), reasons
