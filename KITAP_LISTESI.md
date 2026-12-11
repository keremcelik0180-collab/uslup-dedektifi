# Kitap Listesi — derlem için istenen metinler

> Güncel: 9 Aralık 2026 · **Derlem dondurma: 20 Aralık** (sonra gelenler dış test / Dedektif pasajı olur)
> Plan: [PLAN.md](PLAN.md) Faz A

## 1. Dönemlere göre durum

Değerlendirme **yazara göre** yapılıyor (model test yazarını hiç görmüyor). Bu yüzden bir döneme **yeni yazar**
eklemek, aynı yazarın yeni eserinden çok daha değerli. Hedef: her dönemde ≥ 3 yazar, yazar başına ≥ 30 sayfa.

| Dönem | Yazar | Derlemdeki metin | Durum |
|---|---|---|---|
| Tanzimat | Ahmet Mithat | Felâtun Bey ile Râkım Efendi (Ötüken, ilk bölüm, ~2.300 kelime) | ⚠️ kısa |
| Tanzimat | Recaizade Mahmut Ekrem | Araba Sevdası (Özgür Yayınları, orijinal metin, tam roman ~44.500 kelime) | ✅ Can parçası çıkarıldı (dili güncellemiş) |
| Tanzimat | Nabizade Nazım | Karabibik (Anadolu Üniv., tam metin) | ✅ |
| Servet-i Fünun | Halit Ziya | Mai ve Siyah 1–3. kısım (YZ çevrimyazısı, s. 1–416) | ✅ tam roman; 2. ve 3. kısım %1,7 hatalı, kullanıcı kararıyla derlemde (§4) |
| Servet-i Fünun | Mehmet Rauf | Eylül (TDK 2024, tam metin, ~68.700 kelime) | ✅ |
| Servet-i Fünun | Safvet Ziya | Salon Köşelerinde 1. tefrika (YZ çevrimyazısı, 20 pasaj) | ⚠️ kısa → kalan 53 sayfa indirildi (§5) |
| ~~Millî Edebiyat~~ | ~~Ahmet Hikmet~~ | ~~Çağlayanlar (KTB 1987, OCR)~~ | 11 Ara: yazar Servet-i Fünun sayıldı → Çağlayanlar dışlandı |
| Millî Edebiyat | Reşat Nuri | Çalıkuşu (Nurgök 1962, OCR, 60 sayfa) | ⏳ 1 Ocak 2027'de kamu malı → dış test |
| Millî Edebiyat | Ömer Seyfettin | Vikikaynak hikâyeleri | ⏳ hangi baskıdan geldiği doğrulanmalı |
| Erken Cumhuriyet | Esendal · Sabahattin Ali · Sait Faik | Otlakçı · Kuyucaklı Yusuf · Semaver (YKY) | ✅ yeterli, yeni metin gerekmez |

## 2. Öncelik sırası (20 Aralık'a kadar)

| # | Ne | Neden | Alternatif |
|---|---|---|---|
| 1 | ~~Mai ve Siyah 3. kısım~~ | ✅ geldi (8 Ara) | — |
| 2 | **Servet-i Fünun 3. yazar:** Safvet Ziya — *Salon Köşelerinde* (9 Ara: 1. tefrika YZ çevrimyazısı derlemde, hata %1,49, kullanıcı kararıyla; sonraki tefrikalar taramada var) | Dönem değerlendirmesi 2 yazarla çok kırılgan | Ahmet Hikmet — *Haristan ve Gülistan* (1901) |
| 3 | ~~Eylül'den daha fazla sayfa~~ | ✅ TDK baskısı geldi (8 Ara) | — |
| 4 | **Felâtun Bey** ve **Araba Sevdası**'ndan orta/son sayfalar | Tanzimat yazarlarının ikisi çok kısa | Ahmet Mithat — *Hasan Mellah*, *Henüz On Yedi Yaşında* |
| 5 | Tanzimat yeni yazar: Şemsettin Sami — *Taaşşuk-ı Talat ve Fitnat* (Can, açıklamalı orijinal, ISBN 9789750749414) | 4. yazar sonucu sağlamlaştırır | Fatma Aliye — *Muhadarat*; Mizancı Murat — *Turfanda mı Yoksa Turfa mı?* |
| 6 | Ömer Seyfettin'in **baskı künyesi** (Vikikaynak sayfalarının kaynağı) | Doğrulanırsa Millî Edebiyat 2. yazar olur | Ömer Seyfettin'in orijinal metinli bir baskısı |

Safvet Ziya, Fatma Aliye, Mizancı Murat eklenirse dönem etiketlerini ben öneririm (`authors.csv`'de "Claude seçti").

## 3. Kaynak nasıl seçilir?

**Kullanılır:** "Orijinal Metin", "Özgün Metin", "Açıklamalı Orijinal Metin" baskıları · editör notunda "dile
dokunulmadı, yalnız imla/harf çevirisi" diyen baskılar · zor kelimeleri dipnotta açıklayan baskılar ·
1928–1965 arası Latin harfli eski baskıların taramaları (archive.org, Google Books tam görünüm, HathiTrust;
Kanaat, Hilmi, İnkılâp, Semih Lûtfi, Remzi Kitabevi) · Osmanlıca baskıların **YZ çevrimyazısı** (aşağıda).

**Kullanılmaz:** "Günümüz Türkçesiyle", "Sadeleştirilmiş", "Sadeleştiren: …" baskıları · kelimelerin günümüz
karşılıklarıyla değiştirildiği baskılar · künyesi belli olmayan e-kitaplar.

**Ne kadar:** eser başına 30–40 sayfa, tercihen başlangıç/orta/son olmak üzere üç yerden. Önsöz ve sözlük gerekmez.
**Biçim:** metinli PDF en iyisi; taranmış PDF ya da düz, gölgesiz sayfa fotoğrafı da olur (OCR yapılır).

## 4. Osmanlıca baskılar ve YZ çevrimyazısı

Mai ve Siyah, Osmanlıca ilk baskının taramasından **Claude Opus 5.5** ile Latin harfine aktarıldı. Bu yöntem
raporda açıkça yazılır ve şu koşullarla kullanılır (ayrıntı: PLAN.md §4):

- Word dosyasında kitap sayfa işaretleri `[s. 18]` biçiminde kalsın; başa model adı ve tarih yazılsın.
- Sadeleştirme yok: Arapça/Farsça kelimeler, izafetler (`şaşaa-i fevkalâde`), eski ekler aynen kalır.
- Her dosya taramayla en az 5 rastgele sayfada karşılaştırılır; hata oranı %1'i aşarsa derleme girmez.
- Taramanın da gönderilmesi gerekir (karşılaştırma için).

Kontrol sonuçları:
- Mai ve Siyah 1. kısım — s. 1, 18, 79, 45, 134 → 723 kelimede 4 hata (%0,55) → **derlemde**.
- Mai ve Siyah 2. kısım (Claude Sonnet 5.5) — s. 149, 171, 222, 234, 278 → 834 kelimede 14 hata (%1,7) → kural dışı kaldı ama **kullanıcı kararıyla derlemde** (raporda sınırlılık).
  Metinde 434 `[?]` ve 1 `[okunamadı]` işareti var. Hatalar bunların çevresinde yoğun ama işaretsiz hata da var
  (ör. s. 171 "yer bilmek" yerine "verebilmek", "sonra Gautier'ler" yerine "sonra gelenleri").
- Mai ve Siyah 3. kısım (Opus 5.5) — s. 289, 323, 362, 374, 411 → 787 kelimede 13 hata (%1,7) → kullanıcı kararıyla
  derlemde. s. 417–418 el yazısı ve silik; çevirmen okuyamadı, alınmadı.
  Yeniden denenecekse: sayfaları tek tek ve yüksek çözünürlükte vermek, emin olunamayan kelimeyi tahmin etmeden işaretlemek.

## 5. Kullanılamayanlar (kayıt için)

| Kaynak | Neden |
|---|---|
| Mai ve Siyah — Ötüken 2024, İnkılâp 1988 | Sadeleştirilmiş ("matbaa" → "basımevi") |
| İntibah (Ötüken), Araba Sevdası (eski baskı), Sergüzeşt (Bordo Siyah) | Sadeleştirilmiş |
| Çalıkuşu — CepSitesi e-kitabı | Bozuk ("ş" → "s"), künyesiz |
| İntibah, Cezmi, Bir Şi'r-i Hayal — Osmanlıca taramalar | Henüz çevrimyazısı yok (§4 ile yapılabilir) |
| Felâtun Bey — Can önizlemesi | Ötüken parçasıyla aynı sayfalar; edisyon karşılaştırması için saklandı |
| Aşk-ı Memnu, Ömer Seyfettin — Vikikaynak | Hangi baskıdan geldiği belirsiz; doğrulanana kadar dışarıda |

## 5. Servet-i Fünun veritabanından indirilenler (9 Ara)

Kaynak: [servetifunundergisi.com](http://www.servetifunundergisi.com) (Boğaziçi Üniv. TDE, TÜBİTAK 1001 no. 115K608).
Bu kaynak derginin 1896–1901 sayılarının sayfa taramalarını içeriyor. Açık lisans yok, bu yüzden taramalar yerelde
tutuluyor (`paylaşım=yerel`). Toplam 262 sayfa, eser başına birleştirildi. Yer:
`data/yerel/raw/servetifunun/birlesik/` (git dışı). İçindekiler `icindekiler.tsv`, sayfa listesi `liste.tsv`'de.
İndirme ve birleştirme betikleri de aynı klasörde. Her PDF'te sayfa başına "Sayı X, s. Y" yer imi var.

Opus'a çevirtirken §4 kuralları geçerli. Ek olarak:
- Her sayfanın başına `[sayı X, s. Y]` işareti konmalı.
- Dergi sayfası iki sütunlu, sağ sütundan başlanır.
- Aynı sayfadaki başka yazılar (haber, şiir, resim altı) atlanmalı.

| # | Dosya | Sayfa | Ne kazandırır | Etiket |
|---|---|---|---|---|
| 1 | `safvet_ziya__salon_koselerinde_devam_386-412.pdf` | 53 | Safvet Ziya 20 → 60 pasaj (tavan) | ✅ Servet-i Fünun (Claude seçti, 9 Ara) |
| 2 | `samipasazade_sezai__mihriban.pdf` | 5 | **Tanzimat 4. yazar** (orijinal metin; Sergüzeşt baskısı sadeleştirilmiş olduğu için dışlanmıştı) | ✅ Tanzimat (authors.csv) |
| 3 | `_TOPLU__tevfik_fikret__kisa_hikayeler.pdf` | 7 | **Servet-i Fünun yeni yazar** (Vedia'dan Bir Parça, Tarlada, Meftur-ı Gayret; ö. 1915) | ⏳ Servet-i Fünun önerilir; danışmana sorulacak |
| 4 | `_TOPLU__ahmet_hikmet__kisa_hikayeler.pdf` | 34 | 13 hikâye (1896–1901). Servet-i Fünun sayılırsa **yeni yazar** | ✅ 11 Ara kullanıcı kararı: Servet-i Fünun. 8 hikâye Opus'ta çevrildi; eksik sayfalar `birlesik_ek/` |
| 5 | `_TOPLU__ali_ekrem__kisa_hikayeler.pdf` | 35 | 13 hikâye ("A. Nadir" takma adıyla; ö. 1937) | ⏳ dönemi belirsiz → danışman |
| 6 | `_TOPLU__faik_ali__kisa_hikayeler.pdf` · `cenap_sahabettin__lane_i_elhan.pdf` · `huseyin_suat__ama.pdf` | 6 · 1 · 1 | Çok kısa; Faik Âli (ö. 1950) belki yeni yazar | ⏳ |
| 7 | `_TOPLU__safvet_ziya__kisa_hikayeler.pdf` | 53 | Yedek: Salon Köşelerinde yetmezse | ✅ |
| 8 | `recaizade__araba_sevdasi.pdf` | 62 | Yazar eklemez; Özgür baskısının "idi/ile/ise"yi koruduğunu kontrol eder | ✅ Tanzimat |

**Eksikler:**
- *Araba Sevdası:* 4 sayfa sitenin taramasında da yok (araba-sevdasi-2, -55, -56, -63 kayıtları).
- *Hüseyin Cahit* (*Hayal İçinde* 50 sayfa ve hikâyeler) indirilmedi: yazar 1957'de öldü, metinleri 2028'e kadar telifli.

Yeni yazarlar `authors.csv`'ye metin gelince eklenecek (ölüm yılı kaynağıyla). Tevfik Fikret ve Faik Âli
için dönem etiketi "Claude seçti" diye işaretlenir. Ahmet Hikmet ve Ali Ekrem: kullanıcı kararıyla Servet-i Fünun (11 Ara).
