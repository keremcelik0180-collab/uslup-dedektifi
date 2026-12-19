import unicodedata

from uslup.normalize import normalize_text, split_paragraphs, strip_circumflex


def test_nfc_composes_circumflex():
    decomposed = "hâla"  # a + birleşik şapka
    assert normalize_text(decomposed) == "hâla"
    assert unicodedata.is_normalized("NFC", normalize_text(decomposed))


def test_quotes_unified():
    assert normalize_text("“Gel” dedi, ‘İstanbul’a’ «git»") == "\"Gel\" dedi, 'İstanbul'a' \"git\""


def test_dashes_unified_but_hyphen_kept():
    assert normalize_text("– Evet — dedi ― hep -- aynı. Ziya-yı şems") == "— Evet — dedi — hep — aynı. Ziya-yı şems"


def test_spaced_hyphen_becomes_dialogue_dash():
    raw = "- Bu Adnan Bey de!\n\nvalide - kırk beş senenin - dedi. Ziya-yı şems, 1908-1918."
    assert normalize_text(raw) == "— Bu Adnan Bey de!\n\nvalide — kırk beş senenin — dedi. Ziya-yı şems, 1908-1918."


def test_leading_hyphen_without_space_is_dialogue_dash():
    raw = "-Gelmedi.\n\n-Sabah ezanı okundu.\n\n1908-1918 arası, ziya-yı şems."
    assert normalize_text(raw) == "— Gelmedi.\n\n— Sabah ezanı okundu.\n\n1908-1918 arası, ziya-yı şems."


def test_space_before_punctuation_removed():
    assert normalize_text("dedi ki : Gel ; git , ne ? Ah ! Sus …") == "dedi ki: Gel; git, ne? Ah! Sus…"


def test_ellipsis():
    assert normalize_text("Bekledi... bekledi.... ve…") == "Bekledi… bekledi… ve…"


def test_invisible_and_special_spaces():
    assert normalize_text("ka­lem ve​defter satır") == "kalem vedefter satır"


def test_paragraphs_and_line_joining():
    raw = "Birinci satır\nikinci satır.\r\n\r\n\n  İkinci   paragraf.  \n\n\n"
    out = normalize_text(raw)
    assert out == "Birinci satır ikinci satır.\n\nİkinci paragraf."
    assert split_paragraphs(out) == ["Birinci satır ikinci satır.", "İkinci paragraf."]


def test_idempotent():
    raw = "“Ah”... – dedi.\n\nSonra sustu."
    once = normalize_text(raw)
    assert normalize_text(once) == once


def test_strip_circumflex():
    assert strip_circumflex("Kâtip, dînî, Ûmit, Âşık") == "Katip, dini, Umit, Aşık"


def test_shared_fixture_matches():
    """shared/fixtures/normalize.json: TS normalizeText de aynı çıktıları vermeli (web/src/lib/lab.test.ts)."""
    import json

    from uslup.paths import REPO_ROOT

    cases = json.loads((REPO_ROOT / "shared" / "fixtures" / "normalize.json").read_text(encoding="utf-8"))["vakalar"]
    for c in cases:
        assert normalize_text(c["girdi"]) == c["beklenen"]
