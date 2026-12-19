# Değerlendirme raporu (otomatik üretildi: `python -m uslup.evaluate`)

Bölme: yazar dışarıda (leave-one-author-out), 11 katman. Yazar başına en çok 60 pasaj, tohum 2027. Güven aralığı: yazarların küme bootstrap'ı (2000 tekrar).

**Dışlanan dönemler:** yok

## Kullanılan pasajlar

| dönem | yazar | pasaj |
|---|---|---|
| Erken Cumhuriyet | Memduh Şevket Esendal | 60 |
| Erken Cumhuriyet | Sabahattin Ali | 60 |
| Erken Cumhuriyet | Sait Faik Abasıyanık | 60 |
| Servet-i Fünun | Halit Ziya Uşaklıgil | 60 |
| Servet-i Fünun | Mehmet Rauf | 60 |
| Servet-i Fünun | Safvet Ziya | 60 |
| Servet-i Fünun | Tevfik Fikret | 27 |
| Tanzimat | Ahmet Mithat | 13 |
| Tanzimat | Nabizade Nazım | 60 |
| Tanzimat | Recaizade Mahmut Ekrem | 60 |
| Tanzimat | Samipaşazade Sezai | 45 |

## Modeller

- `cogunluk`: Çoğunluk sınıfı (taban çizgisi)
- `lr`: Lojistik regresyon, 55 açıklanabilir özellik
- `lr_noktalamasiz`: Lojistik regresyon, noktalama özellikleri çıkarılmış (edisyon ablation'ı)
- `lr_izafetsiz`: Lojistik regresyon, tireli izafet sayımı çıkarılmış (yazım ablation'ı; şapka zaten sayılmıyor)
- `lr_baskiya_duyarsiz`: Lojistik regresyon; noktalama, izafet ve ayrı/bitişik yazılabilen idi/imiş/ise/iken/ile çıkarılmış (SONRADAN EKLENDİ: Can ↔ Özgür bulgusu üzerine)
- `agac`: Karar ağacı, 55 özellik
- `karakter`: Karakter 2–4-gram TF-IDF + lojistik regresyon

## Sonuçlar (pasaj düzeyi; yazar oylaması ayrı sütunda)

| model | makro_f1 | f1_alt_%95 | f1_ust_%95 | dogruluk | yazar_dogrulugu_ort | yazar_dogrulugu_std | yazar_oylama_dogru |
|---|---|---|---|---|---|---|---|
| cogunluk | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0/11 |
| lr | 0.606 | 0.516 | 0.678 | 0.611 | 0.584 | 0.191 | 9/11 |
| lr_noktalamasiz | 0.505 | 0.412 | 0.588 | 0.508 | 0.482 | 0.213 | 7/11 |
| lr_izafetsiz | 0.581 | 0.470 | 0.669 | 0.582 | 0.601 | 0.208 | 9/11 |
| lr_baskiya_duyarsiz | 0.442 | 0.395 | 0.506 | 0.448 | 0.481 | 0.192 | 6/11 |
| agac | 0.775 | 0.717 | 0.834 | 0.777 | 0.781 | 0.147 | 11/11 |
| karakter | 0.606 | 0.426 | 0.762 | 0.625 | 0.649 | 0.358 | 8/11 |
| sans | 0.333 | — | — | 0.333 | — | — | — |

## Karışıklık matrisi — `lr`

|  | Erken Cumhuriyet | Servet-i Fünun | Tanzimat |
|---|---|---|---|
| gerçek: Erken Cumhuriyet | 137 | 17 | 26 |
| gerçek: Servet-i Fünun | 49 | 120 | 38 |
| gerçek: Tanzimat | 42 | 48 | 88 |

## Yazar başına — `lr`

| yazar | gercek | oy | dogru | pasaj_dogrulugu | pasaj |
|---|---|---|---|---|---|
| Ahmet Mithat | Tanzimat | Erken Cumhuriyet | False | 0.308 | 13 |
| Halit Ziya Uşaklıgil | Servet-i Fünun | Servet-i Fünun | True | 0.617 | 60 |
| Mehmet Rauf | Servet-i Fünun | Servet-i Fünun | True | 0.483 | 60 |
| Memduh Şevket Esendal | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.817 | 60 |
| Nabizade Nazım | Tanzimat | Tanzimat | True | 0.633 | 60 |
| Recaizade Mahmut Ekrem | Tanzimat | Tanzimat | True | 0.583 | 60 |
| Sabahattin Ali | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.567 | 60 |
| Safvet Ziya | Servet-i Fünun | Servet-i Fünun | True | 0.600 | 60 |
| Sait Faik Abasıyanık | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.900 | 60 |
| Samipaşazade Sezai | Tanzimat | Servet-i Fünun | False | 0.244 | 45 |
| Tevfik Fikret | Servet-i Fünun | Servet-i Fünun | True | 0.667 | 27 |

## En etkili 12 özellik (tüm veride LR, standartlaştırılmış katsayı; yorum içindir, skor değildir)

| özellik | Erken Cumhuriyet | Servet-i Fünun | Tanzimat | en_buyuk_mutlak |
|---|---|---|---|---|
| p_noktali_virgul | -0.144 | 0.379 | -0.235 | 0.379 |
| p_virgul | 0.165 | 0.192 | -0.357 | 0.357 |
| ek_izafet | -0.328 | 0.205 | 0.123 | 0.328 |
| fw_idi | -0.249 | -0.008 | 0.257 | 0.257 |
| koken_ar_fa | -0.253 | 0.088 | 0.166 | 0.253 |
| cumle_uzunlugu | -0.210 | 0.133 | 0.077 | 0.210 |
| fw_ki | -0.162 | 0.176 | -0.014 | 0.176 |
| ek_mekte | -0.080 | -0.086 | 0.166 | 0.166 |
| fw_icin | -0.047 | 0.165 | -0.118 | 0.165 |
| p_iki_nokta | 0.039 | 0.116 | -0.155 | 0.155 |
| fw_artik | -0.084 | 0.151 | -0.067 | 0.151 |
| fw_o | -0.142 | 0.138 | 0.004 | 0.142 |

## Tahmin gerekçeleri (Faz B-4)

Her LR tahmininde katkısı en büyük 3 özellik (standartlaştırılmış değer × tahmin edilen dönemin katsayısı; katman modeliyle) `degerlendirme_tahminler.csv` `gerekce` sütununda. Tahmin edilen döneme göre en sık geçen 5 özellik:

| tahmin | ozellik | pasaj |
|---|---|---|
| Erken Cumhuriyet | ek_izafet | 172 |
| Erken Cumhuriyet | koken_ar_fa | 121 |
| Erken Cumhuriyet | fw_idi | 74 |
| Erken Cumhuriyet | cumle_uzunlugu | 58 |
| Erken Cumhuriyet | p_virgul | 58 |
| Servet-i Fünun | p_noktali_virgul | 97 |
| Servet-i Fünun | ek_izafet | 58 |
| Servet-i Fünun | fw_ki | 51 |
| Servet-i Fünun | fw_artik | 37 |
| Servet-i Fünun | p_virgul | 32 |
| Tanzimat | p_virgul | 105 |
| Tanzimat | p_noktali_virgul | 61 |
| Tanzimat | fw_idi | 52 |
| Tanzimat | fw_ise | 29 |
| Tanzimat | ek_izafet | 28 |

## İkinci soru ve duyarlılık (Faz B-2, B-3; ana LR)

- `ana`: Ana değerlendirme (karşılaştırma için; yazar başına 60 pasaj)
- `eski_yeni`: İki sınıf: Tanzimat + Servet-i Fünun = Eski, Erken Cumhuriyet = Yeni
- `yz_cevrimyazisiz`: YZ çevrimyazısı eserler çıkarılmış
- `tavan_30`: Yazar başına en çok 30 pasaj
- `tavan_yok`: Yazar başına pasaj sınırı yok

| analiz | sınıf | yazar | pasaj | makro_f1 | f1_alt_%95 | f1_ust_%95 | sans | yazar_oylama_dogru | dışlanan |
|---|---|---|---|---|---|---|---|---|---|
| ana | 3 | 11 | 565 | 0.606 | 0.516 | 0.678 | 0.333 | 9/11 | — |
| eski_yeni | 2 | 11 | 565 | 0.729 | 0.624 | 0.826 | 0.483 | 9/11 | — |
| yz_cevrimyazisiz | 2 | 6 | 313 | 0.782 | 0.653 | 0.914 | 0.497 | 6/6 | Servet-i Fünun: yalnız 1 yazar (en az 2 gerekli) |
| tavan_30 | 3 | 11 | 310 | 0.620 | 0.505 | 0.724 | 0.332 | 10/11 | — |
| tavan_yok | 3 | 11 | 2755 | 0.559 | 0.478 | 0.622 | 0.321 | 9/11 | — |

## Şekiller

- `reports/sekiller/sekil1_karisiklik.png`
- `reports/sekiller/sekil2_yazar_dogrulugu.png`
- `reports/sekiller/sekil3_katsayilar.png`
- `reports/sekiller/sekil4_dagilim.png`

## Şişirme kontrolü — edisyon tahmini (Faz B-3)

Aynı 55 özellikle, yazar dışarıda, pasajın **edisyon grubu** tahmin edildi (`uslup/edition.py`). `ham`: özellikler olduğu gibi (dönemle karışık). `donem_artigi`: her özellikten pasajın döneminin eğitim ortalaması çıkarıldı; burada şansın belirgin üstü = dönemden bağımsız edisyon izi = **uyarı**.

Edisyon × dönem (pasaj sayısı, değerlendirmedeki pasajlar):

| edisyon | Erken Cumhuriyet | Servet-i Fünun | Tanzimat |
|---|---|---|---|
| Anadolu Üniv. | 0 | 0 | 60 |
| TDK | 0 | 60 | 0 |
| YKY | 180 | 0 | 0 |
| YZ çevrimyazısı | 0 | 147 | 45 |
| diğer yayınevi | 0 | 0 | 60 |
| Ötüken | 0 | 0 | 13 |

**Sınanamayan gruplar** (yazar dışarıda doğrulama için en az 2 yazar gerekli): Anadolu Üniv.: 1 yazar; TDK: 1 yazar; diğer yayınevi: 1 yazar; Ötüken: 1 yazar

| varyant | makro_f1 | dogruluk | duyarlilik_YKY | duyarlilik_YZ çevrimyazısı | yazar_oylama_dogru |
|---|---|---|---|---|---|
| cogunluk | 0.340 | 0.516 | 0.000 | 1.000 | 4/7 |
| ham | 0.828 | 0.828 | 0.844 | 0.812 | 7/7 |
| donem_artigi | 0.631 | 0.632 | 0.683 | 0.583 | 4/7 |

| varyant | yazar | dönem | gercek | oy | pasaj_dogrulugu | pasaj |
|---|---|---|---|---|---|---|
| ham | Halit Ziya Uşaklıgil | Servet-i Fünun | YZ çevrimyazısı | YZ çevrimyazısı | 0.967 | 60 |
| ham | Memduh Şevket Esendal | Erken Cumhuriyet | YKY | YKY | 0.917 | 60 |
| ham | Sabahattin Ali | Erken Cumhuriyet | YKY | YKY | 0.767 | 60 |
| ham | Safvet Ziya | Servet-i Fünun | YZ çevrimyazısı | YZ çevrimyazısı | 0.667 | 60 |
| ham | Sait Faik Abasıyanık | Erken Cumhuriyet | YKY | YKY | 0.850 | 60 |
| ham | Samipaşazade Sezai | Tanzimat | YZ çevrimyazısı | YZ çevrimyazısı | 0.778 | 45 |
| ham | Tevfik Fikret | Servet-i Fünun | YZ çevrimyazısı | YZ çevrimyazısı | 0.852 | 27 |
| donem_artigi | Halit Ziya Uşaklıgil | Servet-i Fünun | YZ çevrimyazısı | YZ çevrimyazısı | 0.500 | 60 |
| donem_artigi | Memduh Şevket Esendal | Erken Cumhuriyet | YKY | YZ çevrimyazısı | 0.483 | 60 |
| donem_artigi | Sabahattin Ali | Erken Cumhuriyet | YKY | YKY | 0.883 | 60 |
| donem_artigi | Safvet Ziya | Servet-i Fünun | YZ çevrimyazısı | YKY | 0.433 | 60 |
| donem_artigi | Sait Faik Abasıyanık | Erken Cumhuriyet | YKY | YKY | 0.683 | 60 |
| donem_artigi | Samipaşazade Sezai | Tanzimat | YZ çevrimyazısı | YZ çevrimyazısı | 0.978 | 45 |
| donem_artigi | Tevfik Fikret | Servet-i Fünun | YZ çevrimyazısı | YKY | 0.444 | 27 |

## Şişirme kontrolü — aynı metnin iki baskısı (Faz B-3)

`eylul (Can Yayınları)` ↔ `eylul_tdk (Türk Dil Kurumu 2024)`: aynı sayfalar kelime düzeyinde hizalandı (`uslup/edition_pair.py`). A: 1472 kelime; farklı kelime grubu: 64 (yaklaşık 96 kelime, %6.5). Ayrıntı: `reports/edisyon_cift_eylul_tdk_degisiklikler.csv`.

İlk 15 değişiklik:

| tür | eylul (Can Yayınları) | eylul_tdk (Türk Dil Kurumu 2024) |
|---|---|---|
| A'da yok |  | de |
| değişti | hudaretin | hadâretin |
| değişti | ratıp nefhatta | ratib nefahatta |
| değişti | bir-iki | bir iki |
| A'da yok |  | doğru |
| değişti | Babasına | Pederine |
| değişti | razı | irzâ |
| değişti | taşocağında" | "taş ocağında" |
| değişti | men ediyordu. | menediyordu. |
| B'de yok | o, |  |
| değişti | hâlî çöl | kenâr-ı vahdet |
| değişti | men edecek | menedecek |
| değişti | pür tuğyan, | pür-tuğyan, |
| değişti | nazar-ı nüfuzuyla pekiyi | nüfuz-ı nazar ile pek iyi |
| B'de yok | gibi elim |  |

**Özellik farkı** (9 eşli pasaj; etki = ortalama eşli fark / derlem pasajları arası standart sapma; |etki| ≥ 0,5 = baskı farkı pasajlar arası olağan farkın yarısı kadar):

| özellik | eylul (Can Yayınları) | eylul_tdk (Türk Dil Kurumu 2024) | fark | etki |
|---|---|---|---|---|
| p_noktali_virgul | 0.795 | 1.647 | 0.853 | 0.632 |
| p_virgul | 9.168 | 6.996 | -2.172 | -0.566 |
| p_tirnak | 5.734 | 4.486 | -1.248 | -0.410 |
| fw_ile | 0.000 | 0.333 | 0.333 | 0.403 |
| fw_de_da | 0.578 | 1.127 | 0.548 | 0.378 |
| fw_pek | 0.200 | 0.344 | 0.144 | 0.256 |
| p_iki_nokta | 0.491 | 0.743 | 0.252 | 0.194 |
| ek_izafet | 0.756 | 1.162 | 0.406 | 0.160 |
| p_unlem | 0.884 | 0.617 | -0.267 | -0.153 |
| p_tire | 0.000 | 0.410 | 0.410 | 0.148 |
| fw_gibi | 1.116 | 1.015 | -0.101 | -0.140 |
| p_uc_nokta | 1.313 | 1.093 | -0.220 | -0.130 |

**Dönem tahmini** (ana LR, yazarın eserleri eğitim dışı; gerçek dönem: Servet-i Fünun). İki baskıda aynı tahmin: 6/9 pasaj.

| tahmin | eylul (Can Yayınları) | eylul_tdk (Türk Dil Kurumu 2024) |
|---|---|---|
| Erken Cumhuriyet | 3 | 2 |
| Servet-i Fünun | 4 | 5 |
| Tanzimat | 2 | 2 |

## Şişirme kontrolü — aynı metnin iki baskısı (Faz B-3)

`araba_sevdasi (Can Yayınları 2019)` ↔ `araba_sevdasi_ozgur (Özgür Yayınları)`: aynı sayfalar kelime düzeyinde hizalandı (`uslup/edition_pair.py`). A: 1601 kelime; farklı kelime grubu: 74 (yaklaşık 139 kelime, %8.7). Ayrıntı: `reports/edisyon_cift_araba_sevdasi_ozgur_degisiklikler.csv`.

İlk 15 değişiklik:

| tür | araba_sevdasi (Can Yayınları 2019) | araba_sevdasi_ozgur (Özgür Yayınları) |
|---|---|---|
| değişti | içinse | için ise |
| değişti | veya | ve |
| değişti | hususuyla | hususiyle |
| değişti | kazmayaysa | kazmaya ise |
| değişti | değilken | değil iken |
| değişti | memzuc | memzuç |
| değişti | istiğrapla | istiğrap ile |
| değişti | hikâyelerse | hikâyeler ise |
| değişti | müellimdir! | mü'limdir!.. |
| değişti | Teşrinisani, sene | Teşrin-i Sani |
| B'de yok | 1.28Kasım1889.(Y.N.) |  |
| değişti | mevkisinden | mevkiinden |
| değişti | olunursa | olunur ise |
| değişti | münteha-i | münteha-yı |
| değişti | Duvarla | Duvar ile |

**Özellik farkı** (15 eşli pasaj; etki = ortalama eşli fark / derlem pasajları arası standart sapma; |etki| ≥ 0,5 = baskı farkı pasajlar arası olağan farkın yarısı kadar):

| özellik | araba_sevdasi (Can Yayınları 2019) | araba_sevdasi_ozgur (Özgür Yayınları) | fark | etki |
|---|---|---|---|---|
| fw_ise | 0.108 | 0.595 | 0.487 | 1.490 |
| fw_ile | 0.038 | 0.638 | 0.600 | 0.727 |
| fw_idi | 0.000 | 0.877 | 0.877 | 0.601 |
| fw_iken | 0.000 | 0.114 | 0.114 | 0.555 |
| p_tirnak | 1.948 | 0.284 | -1.664 | -0.546 |
| fw_veya | 0.138 | 0.065 | -0.073 | -0.327 |
| kelime_uzunlugu | 6.195 | 6.064 | -0.131 | -0.319 |
| p_virgul | 2.981 | 4.012 | 1.031 | 0.269 |
| uzun_kelime | 11.390 | 10.357 | -1.033 | -0.264 |
| mattr | 0.923 | 0.919 | -0.004 | -0.091 |
| p_noktali_virgul | 0.121 | 0.000 | -0.121 | -0.090 |
| cumle_uzunlugu | 32.081 | 32.625 | 0.544 | 0.071 |

**Dönem tahmini** (ana LR, yazarın eserleri eğitim dışı; gerçek dönem: Tanzimat). İki baskıda aynı tahmin: 13/15 pasaj.

| tahmin | araba_sevdasi (Can Yayınları 2019) | araba_sevdasi_ozgur (Özgür Yayınları) |
|---|---|---|
| Erken Cumhuriyet | 3 | 1 |
| Servet-i Fünun | 3 | 3 |
| Tanzimat | 9 | 11 |
