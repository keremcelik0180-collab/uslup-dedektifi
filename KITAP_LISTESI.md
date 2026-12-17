# Kitap Listesi — derlem için istenen metinler

> Güncel: 17 Aralık 2026 · **Derlem dondurma: 20 Aralık** (sonra gelenler dış test / Dedektif pasajı olur)
> Plan: [PLAN.md](PLAN.md) Faz A

## 1. Dönemlere göre durum

Değerlendirme **yazara göre** yapılıyor (model test yazarını hiç görmüyor). Bu yüzden bir döneme **yeni yazar**
eklemek, aynı yazarın yeni eserinden çok daha değerli. Hedef: her dönemde ≥ 3 yazar, yazar başına ≥ 30 sayfa.

| Dönem | Yazar | Derlemdeki metin | Durum |
|---|---|---|---|
| Tanzimat | Ahmet Mithat | Felâtun Bey ile Râkım Efendi (Ötüken, ilk bölüm, ~2.300 kelime) | ⚠️ kısa |
| Tanzimat | Recaizade Mahmut Ekrem | Araba Sevdası (Özgür Yayınları, orijinal metin, tam roman ~44.500 kelime) | ✅ Can parçası çıkarıldı (dili güncellemiş) |
| Tanzimat | Nabizade Nazım | Karabibik (Anadolu Üniv., tam metin) | ✅ |
| Tanzimat | Samipaşazade Sezai | Mihriban + Musahabe-i Edebiye (YZ çevrimyazısı, 45 pasaj) | ✅ 17 Ara, §4 %0,80 |
| Servet-i Fünun | Halit Ziya | Mai ve Siyah 1–3. kısım (YZ çevrimyazısı, s. 1–416) | ✅ tam roman; 2. ve 3. kısım %1,7 hatalı, kullanıcı kararıyla derlemde (§4) |
| Servet-i Fünun | Mehmet Rauf | Eylül (TDK 2024, tam metin, ~68.700 kelime) | ✅ |
| Servet-i Fünun | Safvet Ziya | Salon Köşelerinde 1–3. tefrika (YZ çevrimyazısı, 97 pasaj) | ✅ 17 Ara, 2.–3. tefrika §4 %0,45 |
| Servet-i Fünun | Tevfik Fikret | Vedia'dan Bir Parça, Tarlada, Meftur-ı Gayret (YZ çevrimyazısı, 27 pasaj) | ✅ 17 Ara, §4 %0,89 (sınıra yakın). Tarlada/Meftur-ı Gayret "Es'ad Necîb" imzalı → **danışmanla doğrulanacak** |
| ~~Millî Edebiyat~~ | ~~Ahmet Hikmet~~ | ~~Çağlayanlar (KTB 1987, OCR)~~ | 11 Ara: yazar Servet-i Fünun sayıldı → Çağlayanlar dışlandı |
| Millî Edebiyat | Reşat Nuri | Çalıkuşu (Nurgök 1962, OCR, 60 sayfa) | ⏳ 1 Ocak 2027'de kamu malı → dış test |
| Millî Edebiyat | Ömer Seyfettin | Vikikaynak hikâyeleri | ⏳ hangi baskıdan geldiği doğrulanmalı |
| Erken Cumhuriyet | Esendal · Sabahattin Ali · Sait Faik | Otlakçı · Kuyucaklı Yusuf · Semaver (YKY) | ✅ yazar yeterli; baskı kontrolü için YKY dışı ~20 sayfa isteniyor (§2) |

## 2. İstenen eserler (16 Ara'da güncellendi; son gün 20 Aralık)

> **Servet-i Fünun: yeni eser aranmıyor** (kullanıcı kararı, 16 Ara). Eldeki taramalar yeterli; kalan iş çevrimyazı (aşağıda).
> Millî Edebiyat hedef değil. Çalıkuşu 1 Ocak 2027'de dış test olarak eklenir (metin hazır).

| # | Eser | Neden | Ne kadar |
|---|---|---|---|
| 1 | **Ahmet Mithat** — *Felâtun Bey ile Râkım Efendi*'nin kalanı; olmazsa *Henüz On Yedi Yaşında* ya da *Hasan Mellâh* | Yalnız 13 pasajla en zayıf yazar | ≥ 30 sayfa |
| 2 | **Şemsettin Sami** — *Taaşşuk-ı Talat ve Fitnat* | Tanzimat'a 4. yazar (etiketi danışman onaylı) | ≥ 30 sayfa |
| 3 | ***Kuyucaklı Yusuf* ya da *Semaver*'in YKY dışında bir baskısı** | Erken Cumhuriyet'in tamamı YKY; baskı etkisini ölçmek için aynı sayfaların başka baskısı gerekir | baştan ~20 sayfa |
| 4 | (Zaman kalırsa) **Namık Kemal** — *İntibah*, sadeleştirilmemiş | Tanzimat'a 5. yazar | ≥ 30 sayfa |

1, 2 ve 4'te Can baskısı son çare: Can'ın *Eylül* ve *Araba Sevdası* baskıları başka baskılardan ~%6,5 ve ~%8,7 farklı çıktı.

**Opus'a çevrilecekler** (16 Ara; **1–3 bitti, 17 Ara'da derlemde**): `data/yerel/opus_paketi/`, istem `0_ISTEM.txt`. Yalnız hikâyenin geçtiği sütunlar okuma sırasıyla kesilip büyütüldü;
`birlesik_ek/` yerine bunlar kullanılır. Sırayla:
1. `1_fikret_tarlada.pdf`, `2_fikret_meftur_i_gayret.pdf` (s. 313 eklendi, hikâye orada bitiyor)
2. `3_sezai_mihriban.pdf`, `4_sezai_musahabe.pdf`
3. `5_salon_386-387.pdf`, `6_salon_388-389.pdf` (11 sayfa; yazar başına tavan 60 pasaj olduğundan 53 sayfanın tamamı gerekmiyor)

Ahmet Hikmet, Faik Âli, Ali Ekrem, Cenap Şahabettin ve Hüseyin Suat ancak bunlar bitince ve zaman kalırsa.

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
- 17 Ara, Servet-i Fünun dergisi çevrimyazıları (Opus 5.5, kesilmiş sütunlar; tohum 20261217, rastgele sütun kırpıntıları,
  11 Ara örneklemiyle birlikte; düzeltmeler `duzeltmeler.csv`'de, 13 satır):
  - Tevfik Fikret (3 hikâye) — 564 kelimede 5 hata (%0,89) → **derlemde**
  - Sezai (Mihriban, Musahabe-i Edebiye) — 628 kelimede 5 hata (%0,80) → **derlemde** (ilk 4 kırpıntı < 500 kelime olduğundan aynı tohumla 2 kırpıntı eklendi)
  - Salon Köşelerinde 2.–3. tefrika (sayı 386–389) — 662 kelimede 3 hata (%0,45) → **derlemde**

## 5. Kullanılamayanlar (kayıt için)

| Kaynak | Neden |
|---|---|
| Mai ve Siyah — Ötüken 2024, İnkılâp 1988 | Sadeleştirilmiş ("matbaa" → "basımevi") |
| İntibah (Ötüken), Araba Sevdası (eski baskı), Sergüzeşt (Bordo Siyah) | Sadeleştirilmiş |
| Çalıkuşu — CepSitesi e-kitabı | Bozuk ("ş" → "s"), künyesiz |
| İntibah, Cezmi, Bir Şi'r-i Hayal — Osmanlıca taramalar | Henüz çevrimyazısı yok (§4 ile yapılabilir) |
| Felâtun Bey — Can önizlemesi | Ötüken parçasıyla aynı sayfalar; edisyon karşılaştırması için saklandı |
| Aşk-ı Memnu, Ömer Seyfettin — Vikikaynak | Hangi baskıdan geldiği belirsiz; doğrulanana kadar dışarıda |

## 6. Servet-i Fünun veritabanından indirilenler (9 Ara; öncelik 11 Ara'da güncellendi)

Kaynak: [servetifunundergisi.com](http://www.servetifunundergisi.com) (Boğaziçi Üniv. TDE, TÜBİTAK 1001 no. 115K608).
Derginin 1896–1901 sayılarının sayfa taramaları. Açık lisans yok, bu yüzden her şey yerelde (`paylaşım=yerel`, git dışı):

- `data/yerel/raw/servetifunun/birlesik/` — eser başına PDF'ler (262 sayfa; `icindekiler.tsv`, `liste.tsv`).
- `data/yerel/raw/servetifunun/birlesik_ek/` — **17 ek PDF (`*_EK.pdf`)**: sitede eser kaydına bağlı olmadığı için ilk
  indirmede gelmeyen devam sayfaları. Opus'a ana PDF'i değil **bunları** göndermek gerekiyor. Sitede de olmayanlar:
  İki Mektup s. 345, Bir Menekşenin Sergüzeşti s. 36. Lane-i Münkesir 533. sayıda tefrika edilmemiş görünüyor
  (s. 200–208'de yok; s. 193–199 bakılmadı).
- `data/yerel/raw/elle/<eser_id>.txt` — gelen çevrimyazıların **dokunulmamış** kopyaları (Faik Âli'nin ikinci
  okumaları `*_okuma2.txt`). Düzeltmeler yalnız `data/duzeltmeler.csv`'de, taramadaki karşılığı gerekçede yazılı.

### Çevrimyazı kontrolü (§4 örneklemi, 11 Ara, tohum 20261211)

Rastgele seçilen sayfa yarılarında çevrimyazı taramayla kelime kelime karşılaştırıldı. Bulunan hataların hepsi
`duzeltmeler.csv`'ye işlendi (13 kural). Örneklem §4'ün istediği ≥ 500 kelimenin altında; oranlar **ön sonuç**.

| Yazar (dosyalar) | Kontrol edilen | Hata | Oran | Durum |
|---|---|---|---|---|
| Tevfik Fikret (3) | 436 s.311, 260 s.403 (~155 kelime) | 1 | ~%0,6 | ✅ eşiğin altında görünüyor; örneklem tamamlanacak |
| Hüseyin Suat (1) | 274 s.220 (~40) | 0 | — | örneklem küçük |
| Cenap Şahabettin (1) | 304 s.280 (~45) | 1 | ~%2 | örneklem küçük |
| Sâmipaşazâde Sezai (2) | 292 s.90 (~45) | 2 | ~%4 | ⚠️ büyük olasılıkla eşiği aşar |
| Faik Âli (3; iki ayrı okuma) | 512 s.278 (~45) | 1. okuma 2 · 2. okuma 2 | ~%4 | ⚠️ iki okuma birbirinden kelimelerin ~%13'ünde ayrışıyor |
| Ahmet Hikmet (8) | 532 s.187, 516 s.339 (~140) | 12 | **~%8,6** | ❌ yeniden çevrimyazı gerekli |

Gözlemler:
- **Kalite dosya kümesine göre değişiyor.** Fikret, Sezai, Suat ve Cenap dosyaları (`.txt`, başlığında "sadeleştirme
  yapılmamıştır" notu, tutarlı eski imla) belirgin daha iyi; Ahmet Hikmet `.md` dosyaları anlamı bozan okumalarla dolu
  ("sayfiye" → "sefiye", "önünde" → "o günde", "geleyim, çarımı" → "koşayım, çarşı"). Ahmet Hikmet'i Fikret
  dosyalarının yapıldığı ayarla yeniden çevirtmek en hızlı çözüm.
- **Sistematik hata:** Opus طالغه/طالغین'i "tâli'a/tâli'gîn" okuyor; doğrusu **dalga/dalgın** (Cenap, Faik Âli
  2. okuma; 2. okumada "hiçliğe ma'rûz bir tâli'i" de büyük olasılıkla "dağ"). Çevirtirken Opus'a bunu söyle.
- Taramalar yalnız 880×1280 piksel; üç sütunlu sayfalarda harfler çok küçük. Hata oranının asıl sebebi bu.
- İmla (-dı/-tı) tutarsızlığı `ek_mekte` dışında özellikleri etkilemiyor; `ek_mekte` 11 Ara'da düzeltildi (sürüm 2).

### Öncelik sırası (11 Ara; güncel sıra §2'de)

| # | İş | Neden | Ne gerekiyor |
|---|---|---|---|
| 1 | **Tevfik Fikret** — 3 hikâye (~2.400 kelime) | Servet-i Fünun'a 4. yazar; kalite en iyi | `tevfik_fikret__meftur_i_gayret_EK`, `__tarlada_EK` çevirisi → örneklemi 500 kelimeye tamamla → derleme al |
| 2 | **Sezai** — Mihriban + Musâhabe-i Edebiye (~3.300 kelime) | Tanzimat'a 4. yazar; Ahmet Mithat yalnız 13 pasaj | `samipasazade_sezai__mihriban_EK`, `__musahabe_i_edebiye_EK` çevirisi → tam §4. %1'i aşarsa: kullanıcı istisnası mı, dışarıda mı? |
| 3 | **Salon Köşelerinde devam** (53 s.) | Safvet Ziya 20 → 60 pasaj; Servet-i Fünun'un en zayıf yazarı | Çeviri (Fikret dosyalarının ayarıyla) → §4 |
| 4 | **Ahmet Hikmet** — 8 hikâye yeniden (~12.000 kelime) | Servet-i Fünun'a büyük yazar, ama şu anki çeviri ~%8,6 hatalı | Ana PDF + `ahmet_hikmet__*_EK.pdf`'leri iyi ayarla **yeniden** çevirt; mevcut dosyalar kullanılamaz |
| 5 | **Faik Âli** — 3 hikâye (~2.500 kelime) | Servet-i Fünun yeni yazar | `faik_ali__*_EK` çevirisi; iki okumadan birincisi esas alındı (sistematik dalga hatası yok) → tam §4 |
| 6 | **Ali Ekrem** — 13 hikâye (35 s.) | Etiket kesinleşti (Servet-i Fünun); henüz çevrilmedi | 4–5 bitince, zaman kalırsa |
| 7 | Cenap Şahabettin, Hüseyin Suat, Safvet Ziya *Göksu Dönüşü* | Her biri 1–3 sayfa, ~5 pasaj; Cenap ve Suat tek başına yazar sayılamayacak kadar az | `*_EK` sayfaları; düşük öncelik |
| 8 | `recaizade__araba_sevdasi.pdf` (62 s.) | Yazar eklemez; Özgür baskısının idi/ile/ise'yi koruduğunu sınar | Dondurmadan sonra da olur (edisyon kontrolü) |

**Opus'a verilecek talimat (güncel):** her sayfanın başına `[sayı X, s. Y]`; sağ sütundan başla; aynı sayfadaki başka
yazıları atla; sadeleştirme yok; şüpheli kelimeye `[?]`, okunamayana `[...]`; imla tutarlı olsun (eski imla:
"etdi", "-makda" — hangisi seçilirse tüm metinde aynı); "طالغه" = dalga, "طالغین" = dalgın.

**Eksikler:** *Araba Sevdası* 4 sayfa sitede de yok. *Hüseyin Cahit* (*Hayal İçinde* ve hikâyeler) 2028'e kadar
telifli, indirilmedi.

Yazarlar `authors.csv`'de: Tevfik Fikret, Faik Âli (Claude seçti), Ali Ekrem ve Ahmet Hikmet (kullanıcı kararı, 11 Ara)
Servet-i Fünun; Sezai Tanzimat. Cenap Şahabettin ve Hüseyin Suat metinleri derleme alınırsa eklenecek.
