"""PDF sayfa temizleme testleri. Örnekler gerçek baskıların sayfa düzeninden (kısaltılarak) alınmıştır."""

from uslup.normalize import normalize_text
from uslup.pdftext import clean_page, pages_to_text, parse_page_spec

# Ötüken düzeni: başlıkta "• sayfa", sözcüğe yapışık dipnot numaraları, altta numaralı sözlükçe.
OTUKEN_PAGE = """FELÂTUN BEY ILE RÂKIM EFENDI • 33
Bizim Felâtun Bey bu kadar zengin olduğuna ve kendi hakkında
hüsn-i itimadı71 dahi berkemâl73 bulunduğuna göre tavrından, azametinden
geçilmemek lazım gelir ise de, Felâtun Bey'in hâli bunun aksine idi.
Burada Felâtun Bey'in uşağını zikreyledik de, hâlini birazıcık ol-
sun söylemedik.
Ne zannettiniz ya? Bu iş hay-
lice dirayete mütevakkıftır.83 Mehmetçik asıl büyük efendiye dahi
71 Tam bir güveni.
73 Mükemmel.
83 Bağlıdır."""

# Can Yayınları düzeni: başlıkta yalnız sayfa numarası, dipnot satırları "1." ile başlar.
CAN_PAGE = """26
Süreyya'nın bu gece canı pek sıkılıyordu, "Adam1
bırak!" dedi. Babasına dargınlığını bütün köye teşmil
ediyordu; o kadar ısrar etmiş fakat sahil bir yere gitmeye
babasını razı edememişti.
Genç kadın beş senelik derin bir mukarenetin verdi-
ği nazar-ı nüfuzuyla elim bir sesle sordu4:
1.­"Adam­sen­de!"­anlamında­kullanılmıştır.
4.­1901­baskısında­bu­kısım­yok."""

CHAPTER_START = """Felâtun Bey ile Râkım Efendi
"Biraz da Bugünkü Ahvale1 Bakalım"
BİRİNCİ BÂB2
Felâtun Bey'i tanır mısınız? Hani ya şu Mustafa Merakî Efendi'nin
oğlu diyorum ki babası daha hayatta iken bile ona
anlatılmadık bir şey bırakmamıştı.
1 Hâller.
2 Bölüm."""


def test_otuken_page():
    lines = clean_page(OTUKEN_PAGE)
    text = " ".join(lines)
    assert "• 33" not in text
    assert "itimadı dahi berkemâl bulunduğuna" in text
    assert "mütevakkıftır. Mehmetçik" in text
    assert "Tam bir güveni" not in text and "Bağlıdır" not in text


def test_can_page_footnotes_and_number_header():
    lines = clean_page(CAN_PAGE)
    assert lines[0].startswith("Süreyya")
    assert all("anlamında" not in x for x in lines)
    assert '"Adam' in lines[0] and "Adam1" not in lines[0]
    assert lines[-1].endswith("sordu:")


def test_chapter_heading_and_title_removed():
    lines = clean_page(CHAPTER_START)
    assert lines[0].startswith("Felâtun Bey'i tanır mısınız?")
    assert all("Hâller" not in x for x in lines)


def test_hyphenation_joined_but_izafet_kept():
    text = pages_to_text([OTUKEN_PAGE, CAN_PAGE])
    assert "olsun söylemedik" in text
    assert "haylice dirayete" in text
    assert "verdiği nazar-ı nüfuzuyla" in text
    page = "Bu bir ziya-\nyı şems idi ki uzun uzun bakarak düşündü bu hâli böyle\nve sustu."
    assert "ziya-yı şems" in pages_to_text([page])


def test_paragraphs_and_page_continuation():
    text = normalize_text(pages_to_text([OTUKEN_PAGE, CAN_PAGE]))
    paras = text.split("\n\n")
    # "...aksine idi." tam satır olduğu için paragrafı bitirmez; "sun söylemedik." kısa satırdır, bitirir.
    assert paras[0].endswith("birazıcık olsun söylemedik.")
    # Sayfa sonundaki yarım cümle ("efendiye dahi") sonraki sayfayla aynı paragrafta sürer.
    assert any("efendiye dahi Süreyya'nın" in p for p in paras)


def test_time_in_footnote_is_not_a_marker():
    # Gerçek hata: dipnottaki "19.00" → "00" dipnot numarası sanılıyordu, dipnot metne karışıyordu.
    page = ("25\nBu nisan gününün saat on birde1 başlayan yağmuru\nyarım saat sonra dinmiş, nem-nak bir "
            "hudaretin fevkinde\nşimdi zerrin incileriyle lacivert bir sema titriyordu.\n"
            "1.­Saat­on­ikinin­akşam­ezanından­önce.­yaklaşık­19.00.\n1")
    lines = clean_page(page)
    assert lines[-1].endswith("titriyordu.")
    assert "birde başlayan" in lines[0]


def test_marker_after_bracket_removed():
    page = "Birisi [A], birisi [B]67 harfleridir ve bunlar böyle uzun bir satır içinde\nduruyordu.\n67 Pe harfi."
    assert clean_page(page) == ["Birisi [A], birisi [B] harfleridir ve bunlar böyle uzun bir satır içinde",
                                "duruyordu."]


# Yapı Kredi düzeni (OCR metin katmanı): üstte "numara + kitap adı" ya da "hikâye adı + numara",
# satır sonunda yumuşak tire (U+00AD).
YKY_PAGE = """1 O Otlakçı
Bu ütü işi belki bir saat sürdü. Hepsi bitince ütülediklerini
sıralamaya başladı. Sonra yüzünde ince bir pembelik, du­
daklarında bir gülümsemeyle bu yeleği kocasının iki gömleğinin
arasına soktu."""

YKY_STORY_START = """Gençlik 9
Ge nçlik
Sıcak yaz günü, evde kim varsa, küçük büyük, çoluk çocuk, top­
landılar, öğle yemeğini yediler, sonra da her biri bir yana çekildiler.
Şehre inecekler, giyindiler gittiler ve kimse evde kalmadı o gün."""


def test_yky_running_head_and_soft_hyphen():
    lines = clean_page(YKY_PAGE)
    assert lines[0].startswith("Bu ütü işi")
    text = pages_to_text([YKY_PAGE])
    assert "dudaklarında" in text and "­" not in text


def test_yky_story_title_removed():
    lines = clean_page(YKY_STORY_START)
    assert lines[0].startswith("Sıcak yaz günü")
    assert "toplandılar" in pages_to_text([YKY_STORY_START])


def test_short_body_line_with_punctuation_kept():
    page = "Ali:\nGel buraya, dedi ve uzun uzun pencereden dışarıya baktı, sonra\nyine oturdu."
    assert clean_page(page)[0] == "Ali:"


def test_ocr_page_number_at_bottom_removed():
    page = "Sonra saf, masum bir sesle annesine dönüp ne olduğunu sordu ve\nbekledi.\nlO"
    assert clean_page(page)[-1] == "bekledi."


def test_long_footnote_block_starting_in_upper_half():
    # Karabibik önsözü: dipnotlar sayfanın yarısından fazlası
    page = ("Karabibik\n3\nKarime17\nHakikıyyun18 mesleğinde yazılan roman mütalaa etmemiş19 iseniz işte size bir\n"
            "tane ben takdim20 edeyim.\n17 kâri: okuyucu\n18 hakîkıyyûn: gerçekçi\n19 mütâla'a: okumak\n20 takdim: sunmak\n"
            "21 fuhşiyyât: ahlaksızlıklar\n22 mâlidir: doludur")
    text = " ".join(clean_page(page))
    assert "okuyucu" not in text and "gerçekçi" not in text
    assert text.endswith("takdim edeyim.")


def test_spaced_caps_running_head_removed():
    page = ("6 Ç A L I K U Ş U\nsevinirlerdi. Ben de onları atlatarak bizden gizlemeğe çalıştık-\n"
            "ları hayatı seyrediyormuşum gibi bir şey, bir atlatma ve inti-\nkam zevki duyardım.")
    lines = clean_page(page)
    assert lines[0].startswith("sevinirlerdi")
    assert "çalıştıkları" in pages_to_text([page])


def test_tdk_pipe_running_head_and_glossary_footnotes():
    page = ("18 | Eylül\n Genç kadın pencerenin kenarına dayanarak bir iki uzun nefes\n"
            "aldı, zebun-ı şita12 bir tepe gibi muzlim13 duruyordu, uzun uzun bakarak dinlendi.\n"
            "12   zebun-ı şita: kış yorgunu\n13   muzlim: karanlık")
    lines = clean_page(page)
    assert lines[0].strip().startswith("Genç kadın")
    assert "şita bir tepe gibi muzlim duruyordu" in " ".join(lines)
    assert not any("kış yorgunu" in x for x in lines)
    assert clean_page("Mehmet Rauf | 19\nSatır bir uzun metin burada devam ediyor.")[0].startswith("Satır")


def test_page_of_total_footer_removed():
    page = "Bihruz Bey hemen söze karışarak bahçenin her tarafını gezmeye izin var dedi.\nSon\n273/312"
    assert clean_page(page)[-1].strip() == "Son"


def test_four_digit_footnote_markers():
    page = ("120 | Eylül\nSonra şen havalar geliyordu; Traviata’nın medhali997, Carmen’in marşı, dördüncü\n"
            "perdenin medhali Necip’i bayıltıyordu; buna mukabil1005 kolay parçalar teâkup ediyordu1006.\n"
            "Boğaziçi, Mart-Şubat 1316 (1901) yazıldı ve sonra uzun uzun okundu, çok beğenildi.\n"
            "997    medhal: giriş\n1005    mukabil: karşılık\n1006    teâkup etme: birbirini izleme")
    text = " ".join(clean_page(page))
    assert "mukabil kolay parçalar teâkup ediyordu." in text
    assert "1316 (1901)" in text
    assert "karşılık" not in text and "giriş" not in text


def test_parse_page_spec():
    assert parse_page_spec("s24-26") == [24, 25, 26]
    assert parse_page_spec("s3-4, s9") == [3, 4, 9]
