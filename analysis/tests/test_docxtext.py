import zipfile

import pytest

from uslup.docxtext import clean_editorial_marks, docx_to_text, join_page_breaks, parse_para_spec, plain_to_text


def test_parse_para_spec():
    assert parse_para_spec("p3-") == (3, None)
    assert parse_para_spec("p1-20") == (1, 20)
    with pytest.raises(ValueError):
        parse_para_spec("s3-")


def test_page_marks_removed_and_split_sentences_joined():
    paras = [
        "Ali Şekib hemen cevap vermiş idi:",
        "[s. 2]",  # yalnız işaret: atılır
        "— Hiçbir şey yazamam.",
        "İspanyol havâsının tarab-ı leyyinânesi Ahmed",
        "[s. 139] Cemil'in hayâlhânesinde dolaşıyordu.",  # sayfa sınırı cümleyi bölmüş: birleşir
        "[s. 140] Ertesi gün geldi.",  # önceki cümle bitmiş: ayrı paragraf kalır
        "bir garîbe gibi,",
        "[s. 5] — Pûf! dedi.",  # diyalog çizgisi: birleşmez
    ]
    assert join_page_breaks(paras) == [
        "Ali Şekib hemen cevap vermiş idi:",
        "— Hiçbir şey yazamam.",
        "İspanyol havâsının tarab-ı leyyinânesi Ahmed Cemil'in hayâlhânesinde dolaşıyordu.",
        "Ertesi gün geldi.",
        "bir garîbe gibi,",
        "— Pûf! dedi.",
    ]


def test_docx_to_text_skips_header_paragraphs(tmp_path):
    body = "".join(f"<w:p><w:r><w:t>{t}</w:t></w:r></w:p>" for t in
                   ["Başlık", "Açıklama satırı", "[s. 1] Sofranın etrafında", "[s. 2] yedi kişi idiler."])
    xml = f'<w:document xmlns:w="x"><w:body>{body}<w:p/></w:body></w:document>'
    p = tmp_path / "a.docx"
    with zipfile.ZipFile(p, "w") as z:
        z.writestr("word/document.xml", xml)
    assert docx_to_text(p, "p3-") == "Sofranın etrafında yedi kişi idiler."


def test_editorial_marks_cleaned():
    assert clean_editorial_marks("şemârlarla [?] oraya") == "şemârlarla oraya"
    assert clean_editorial_marks("bu kelime [okunamadı] ta’zîb") == "bu kelime ta’zîb"
    assert clean_editorial_marks("olunca[ya] kadar, mühey[yâ]-yı inkişâf") == "oluncaya kadar, müheyyâ-yı inkişâf"
    assert clean_editorial_marks("te’essüs [?] edemez?") == "te’essüs edemez?"
    assert clean_editorial_marks("[s. 18] Bir") == "[s. 18] Bir"


def test_plain_to_text_dergi_cevrimyazisi():
    raw = """Yazar — Eser
(açıklama)

[sayı 293, s. 104]
haşerât-ı muzırrayı besleyen bir takım
[sayı 293, s. 105]
rutûbeti [?] içinde [...] kalıyordu.
[ŞİİR]
[Not: s. 103 ile s. 106 arasında metin kopuyor.]
— Sus! dedi.
İmza
"""
    assert plain_to_text(raw, "p3-9") == (
        "haşerât-ı muzırrayı besleyen bir takım rutûbeti içinde kalıyordu.\n\n— Sus! dedi.")
