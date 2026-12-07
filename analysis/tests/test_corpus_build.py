import csv
from datetime import date

from helpers import author, make_data_dir, paragraph, work

from uslup.corpus import build, write_outputs

ON = date(2027, 1, 4)


def _text(seed, n_paras=3):
    return "\n\n".join(paragraph(f"{seed}{k}_", 70) for k in range(n_paras)) + "\n"


def test_end_to_end(tmp_path):
    authors = [author("nk"), author("hz", dönem="Servet-i Fünun"), author("telifli", ölüm="1974"),
               author("onaysiz", dönem_onay="bekliyor")]
    works = [work("e1", "nk"), work("e2", "hz", tür="hikâye"), work("e3", "telifli"),
             work("e4", "onaysiz"), work("e5", "nk", eser="Metni yok")]
    texts = {"e1": _text("a"), "e2": _text("b", 2), "e3": _text("c"), "e4": _text("d")}
    data = make_data_dir(tmp_path, authors, works, texts)

    res = build(data, ON, ("roman", "hikâye"), 60)
    assert {r["eser_id"] for r in res.rows} == {"e1", "e2"}
    assert len(res.rows) == 5
    assert res.rows[0]["pasaj_id"] == "e1-0001"
    assert res.rows[0]["dönem"] == "Tanzimat"
    excluded = {e for e, _ in res.excluded}
    assert excluded == {"e3", "e4", "e5"}
    # Her dönemde 1 yazar var → uyarı
    assert len(res.warnings) == 2

    reports = tmp_path / "reports"
    write_outputs(res, data, reports)
    with (data / "corpus.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 5 and rows[0]["paragraf"].startswith("a0_0")
    assert (reports / "derlem_ozeti.csv").read_text(encoding="utf-8").startswith("dönem,yazar,eser,pasaj,kelime")


def test_local_works_used_but_not_published(tmp_path):
    authors = [author("a1"), author("a2")]
    works = [work("acik", "a1"), work("kapali", "a2", kaynak="pdf", paylaşım="yerel")]
    data = make_data_dir(tmp_path, authors, works, {"acik": _text("a", 1), "kapali": _text("k", 1)})
    res = build(data, ON, ("roman",), 60)
    write_outputs(res, data, tmp_path / "reports")
    with (data / "corpus.csv").open(encoding="utf-8") as f:
        public = [r["eser_id"] for r in csv.DictReader(f)]
    with (data / "yerel" / "corpus_tam.csv").open(encoding="utf-8") as f:
        full = [r["eser_id"] for r in csv.DictReader(f)]
    assert public == ["acik"]
    assert sorted(full) == ["acik", "kapali"]


def test_cross_work_duplicate_removes_both(tmp_path):
    shared = paragraph("ortak", 80)
    authors = [author("a1"), author("a2")]
    works = [work("e1", "a1"), work("e2", "a2")]
    texts = {"e1": paragraph("x", 80) + "\n\n" + shared, "e2": shared + "\n\n" + paragraph("y", 80)}
    res = build(make_data_dir(tmp_path, authors, works, texts), ON, ("roman",), 60)
    assert len(res.duplicates) == 1
    assert all("ortak" not in r["paragraf"] for r in res.rows)
    assert len(res.rows) == 2


def test_same_work_duplicate_keeps_first(tmp_path):
    p = paragraph("tekrar", 80)
    data = make_data_dir(tmp_path, [author("a1")], [work("e1", "a1")], {"e1": f"{p}\n\n{p}"})
    res = build(data, ON, ("roman",), 60)
    assert [r["pasaj_id"] for r in res.rows] == ["e1-0001"]
