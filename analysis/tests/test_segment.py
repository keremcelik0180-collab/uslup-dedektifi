from helpers import paragraph

from uslup.segment import find_duplicates, make_passages, word_count


def test_word_count_turkish():
    assert word_count("İstanbul'a gittim, Âşık Veysel'i dinledim.") == 5
    assert word_count("— Hayır! dedi… 1908'de.") == 3


def test_short_paragraphs_merged_until_threshold():
    paras = [paragraph("a", 20), paragraph("b", 20), paragraph("c", 25), paragraph("d", 70)]
    out = make_passages(paras, min_words=60)
    assert len(out) == 2
    assert word_count(out[0]) == 65
    assert word_count(out[1]) == 70


def test_trailing_remainder_joins_previous():
    out = make_passages([paragraph("a", 70), paragraph("b", 10)], min_words=60)
    assert len(out) == 1 and word_count(out[0]) == 80


def test_work_shorter_than_threshold_yields_nothing():
    assert make_passages([paragraph("a", 30)], min_words=60) == []


def test_exact_duplicate_found():
    t = paragraph("x", 80)
    assert find_duplicates([t, paragraph("y", 80), t.upper()]) == [(0, 2, 1.0)]


def test_near_duplicate_found():
    base = paragraph("w", 200)
    edited = base.replace("w5 ", "değişti ").replace("w150 ", "başka ")
    dups = find_duplicates([base, edited])
    assert len(dups) == 1 and dups[0][2] >= 0.8


def test_excerpt_contained_in_longer_passage_found():
    long = paragraph("w", 400)
    excerpt = " ".join(long.split()[100:200])
    assert find_duplicates([long, excerpt])


def test_distinct_texts_not_flagged():
    assert find_duplicates([paragraph(s, 100) for s in "abcde"]) == []
