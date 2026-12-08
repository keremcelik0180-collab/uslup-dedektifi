import pandas as pd

from uslup.edition_pair import align, feature_differences, paired_passages, tokenize


A = ("Süreyya babasına dargınlığını bütün köye teşmil ediyordu, sayfiyeye çıkacakları zaman ısrar etmişti.\n\n"
     "Genç kadın pencerenin kenarına dayanarak bir iki uzun nefes aldı ve gülümsedi.")
B = ("Süreyya pederine dargınlığını bütün köye teşmil ediyordu; sayfiyeye çıkacakları zaman ısrar etmişti.\n\n"
     "Genç kadın pencerenin kenarına dayanarak bir iki uzun nefes aldı ve gülümsedi.\n\n"
     "Bu paragraf yalnız B'de, romanın devamı.")


def test_tokenize_keys_ignore_case_circumflex_punctuation():
    assert [t.key for t in tokenize("Lâkin, HAYÂT!")] == ["lakin", "hayat"]


def test_align_finds_word_change_and_ignores_b_tail():
    al = align(A, B, b_window=3.0)
    assert ("değişti", "babasına", "pederine") in al.changes
    assert all("devamı" not in c[2] for c in al.changes)    # hizalanan bölgenin dışı sayılmaz
    assert B[al.b[al.b_end - 1].start:].startswith("gülümsedi")


def test_paired_passages_map_ranges():
    al = align(A, B)
    pairs = paired_passages(A, B, al, min_words=5)
    assert len(pairs) == 2
    assert pairs[0][1].startswith("Süreyya pederine") and pairs[0][1].endswith("etmişti.")
    assert pairs[1][1].startswith("Genç kadın") and pairs[1][1].endswith("gülümsedi.")


def test_feature_differences_effect_size():
    fa = pd.DataFrame({"f": [1.0, 3.0], "g": [0.0, 0.0]})
    fb = pd.DataFrame({"f": [2.0, 4.0], "g": [0.0, 0.0]})
    out = feature_differences(fa, fb, pd.Series({"f": 2.0, "g": 1.0}), "a", "b")
    assert out.loc["f", "fark"] == 1.0 and out.loc["f", "etki"] == 0.5
    assert out.index[0] == "f"
