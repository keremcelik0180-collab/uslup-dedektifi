import pytest

from uslup.fixes import Fix, apply_fixes, load_fixes

OCR = Fix("e", "ocr_bitisik", "[A-ZÇĞİÖŞÜ][a-zçğıöşü]?", "", "test")


def test_ocr_split_joined_only_if_joined_form_exists():
    text = "Ye niköy uzak. Yeniköy'ün muhtarı geldi. Ya bu adam kim? A damın biri. Adamın adı yok."
    out, applied = apply_fixes(text, [OCR], "e")
    assert out == "Yeniköy uzak. Yeniköy'ün muhtarı geldi. Ya bu adam kim? Adamın biri. Adamın adı yok."
    assert applied[0][1] == 2


def test_lowercase_occurrence_counts_as_evidence():
    out, _ = apply_fixes("Ye ni bir ev. Bu yeni değil.", [OCR], "e")
    assert out.startswith("Yeni bir ev.")


def test_regex_fix_only_for_its_work():
    fx = Fix("k", "regex", r"(?<=[a-zçğıöşü])-(?=[a-zçğıöşü])", "", "test")
    assert apply_fixes("Muaz-zez", [fx], "k")[0] == "Muazzez"
    assert apply_fixes("Muaz-zez", [fx], "baska")[0] == "Muaz-zez"


def test_load_requires_reason(tmp_path):
    p = tmp_path / "duzeltmeler.csv"
    p.write_text("eser_id,tür,desen,yerine,gerekçe\ne,regex,a,b,\n", encoding="utf-8")
    with pytest.raises(ValueError, match="gerekçe"):
        load_fixes(p)


def test_repo_fix_file_is_valid():
    from uslup.paths import DATA_DIR

    assert load_fixes(DATA_DIR / "duzeltmeler.csv")
