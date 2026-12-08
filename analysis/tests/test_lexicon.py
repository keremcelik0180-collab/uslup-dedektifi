from uslup.lexicon import classify, select_candidates, stem_guesses


def test_stem_guesses():
    assert stem_guesses("kitabı") == ["kitab", "kitap"]
    assert stem_guesses("hayatın") == ["hayat"]
    # sorgu ilk bulunanda durur: "kadın" TDK'da var, "kad"/"kat" hiç sorulmaz
    assert stem_guesses("kadınlar") == ["kadın", "kad", "kat"]
    assert stem_guesses("ev") == []
    assert stem_guesses("hayat") == []


def test_classify_tdk_lisan_field():
    assert classify([{"lisan": "", "ozel_mi": "0"}]) == "türkçe"
    assert classify([{"lisan": "Arapça ḥayāt", "ozel_mi": "0"}]) == "arapça"
    assert classify([{"lisan": "Farsça pencere", "ozel_mi": "0"}]) == "farsça"
    assert classify([{"lisan": "Fransızca tramway", "ozel_mi": "0"}]) == "diğer"


def test_classify_conflicting_homographs_is_ambiguous():
    # "yüz" (sayı) ve "yüz" (çehre) ikisi de Türkçe → tutarlı; farklı kökenli eş yazımlar → belirsiz
    assert classify([{"lisan": ""}, {"lisan": ""}]) == "türkçe"
    assert classify([{"lisan": ""}, {"lisan": "Arapça ḳarā"}]) is None


def test_classify_skips_proper_nouns():
    assert classify([{"lisan": "Arapça", "ozel_mi": "1"}, {"lisan": "", "ozel_mi": "0"}]) == "türkçe"


def test_candidates_are_label_blind_top_n_per_work():
    texts = {"a": "Hayat hayat hayat güzel güzel ev", "b": "Lâkin lakin pencere ev"}
    picked = select_candidates(texts, n=2)
    # a: hayat(3), güzel(2); b: lakin(2, şapkasız birleşir), ev → 3 harften kısa, pencere(1)
    assert picked == {"hayat": {"a"}, "güzel": {"a"}, "lakin": {"b"}, "pencere": {"b"}}
