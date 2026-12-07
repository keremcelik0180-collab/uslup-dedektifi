from uslup.normalize import normalize_text
from uslup.wikitext import wikitext_to_text

SAMPLE = """{{başlık
 | başlık = [[Aşk-ı Memnu]]
 | yazar = Halit Ziya {{iç|şablon}}
}}
__NOTOC__
== I ==
<!-- editör notu -->
'''Bihter''' [[Boğaziçi|Boğaz]]'ın sularına baktı.<ref>Dipnot metni</ref> Hava ''serin''di.

<poem>
Bir şiir satırı
</poem>
İkinci paragraf [https://example.org dış bağlantı] ve &nbsp;boşluk.<br/>Satır kırılımı.
{| class="wikitable"
| tablo || hücresi
|}
[[Kategori:Romanlar]]
"""


def test_wikitext_cleaned():
    out = normalize_text(wikitext_to_text(SAMPLE))
    assert out == (
        "Bihter Boğaz'ın sularına baktı. Hava serindi.\n\n"
        "İkinci paragraf dış bağlantı ve boşluk. Satır kırılımı."
    )
