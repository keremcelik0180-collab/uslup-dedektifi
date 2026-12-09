# Değerlendirme raporu (otomatik üretildi: `python -m uslup.evaluate`)

Bölme: yazar dışarıda (leave-one-author-out), 8 katman. Yazar başına en çok 60 pasaj, tohum 2027. Güven aralığı: yazarların küme bootstrap'ı (2000 tekrar).

**Dışlanan dönemler:** Millî Edebiyat: yalnız 1 yazar (en az 2 gerekli)

## Kullanılan pasajlar

| dönem | yazar | pasaj |
|---|---|---|
| Erken Cumhuriyet | Memduh Şevket Esendal | 60 |
| Erken Cumhuriyet | Sabahattin Ali | 60 |
| Erken Cumhuriyet | Sait Faik Abasıyanık | 60 |
| Servet-i Fünun | Halit Ziya Uşaklıgil | 60 |
| Servet-i Fünun | Mehmet Rauf | 60 |
| Tanzimat | Ahmet Mithat | 13 |
| Tanzimat | Nabizade Nazım | 60 |
| Tanzimat | Recaizade Mahmut Ekrem | 60 |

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
| cogunluk | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0/8 |
| lr | 0.576 | 0.449 | 0.680 | 0.600 | 0.625 | 0.242 | 6/8 |
| lr_noktalamasiz | 0.563 | 0.408 | 0.669 | 0.584 | 0.625 | 0.276 | 5/8 |
| lr_izafetsiz | 0.570 | 0.454 | 0.667 | 0.594 | 0.633 | 0.266 | 6/8 |
| lr_baskiya_duyarsiz | 0.497 | 0.344 | 0.636 | 0.513 | 0.553 | 0.259 | 6/8 |
| agac | 0.550 | 0.425 | 0.663 | 0.575 | 0.602 | 0.250 | 7/8 |
| karakter | 0.431 | 0.349 | 0.525 | 0.527 | 0.558 | 0.374 | 4/8 |
| sans | 0.331 | — | — | 0.333 | — | — | — |

## Karışıklık matrisi — `lr`

|  | Erken Cumhuriyet | Servet-i Fünun | Tanzimat |
|---|---|---|---|
| gerçek: Erken Cumhuriyet | 136 | 25 | 19 |
| gerçek: Servet-i Fünun | 45 | 47 | 28 |
| gerçek: Tanzimat | 38 | 18 | 77 |

## Yazar başına — `lr`

| yazar | gercek | oy | dogru | pasaj_dogrulugu | pasaj |
|---|---|---|---|---|---|
| Ahmet Mithat | Tanzimat | Tanzimat | True | 0.846 | 13 |
| Halit Ziya Uşaklıgil | Servet-i Fünun | Servet-i Fünun | True | 0.483 | 60 |
| Mehmet Rauf | Servet-i Fünun | Erken Cumhuriyet | False | 0.300 | 60 |
| Memduh Şevket Esendal | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.817 | 60 |
| Nabizade Nazım | Tanzimat | Tanzimat | True | 0.817 | 60 |
| Recaizade Mahmut Ekrem | Tanzimat | Erken Cumhuriyet | False | 0.283 | 60 |
| Sabahattin Ali | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.617 | 60 |
| Sait Faik Abasıyanık | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.833 | 60 |

## En etkili 12 özellik (tüm veride LR, standartlaştırılmış katsayı; yorum içindir, skor değildir)

| özellik | Erken Cumhuriyet | Servet-i Fünun | Tanzimat | en_buyuk_mutlak |
|---|---|---|---|---|
| p_virgul | 1.167 | 2.423 | -3.590 | 3.590 |
| ek_izafet | -3.391 | 2.389 | 1.003 | 3.391 |
| fw_dahi | 1.235 | -2.942 | 1.707 | 2.942 |
| fw_idi | -2.914 | 0.466 | 2.448 | 2.914 |
| fw_ise | 1.469 | -2.869 | 1.400 | 2.869 |
| ek_mekte | -0.730 | -2.116 | 2.846 | 2.846 |
| fw_yani | -0.314 | -2.423 | 2.738 | 2.738 |
| p_iki_nokta | 1.721 | 0.751 | -2.472 | 2.472 |
| fw_ancak | 0.901 | 1.305 | -2.206 | 2.206 |
| kelime_uzunlugu | 1.255 | 0.604 | -1.859 | 1.859 |
| p_unlem | 0.541 | -1.855 | 1.313 | 1.855 |
| cumle_uzunlugu | -1.842 | 0.862 | 0.980 | 1.842 |

## Şişirme kontrolü — edisyon tahmini (Faz B-3)

Aynı 55 özellikle, yazar dışarıda, pasajın **edisyon grubu** tahmin edildi (`uslup/edition.py`). `ham`: özellikler olduğu gibi (dönemle karışık). `donem_artigi`: her özellikten pasajın döneminin eğitim ortalaması çıkarıldı; burada şansın belirgin üstü = dönemden bağımsız edisyon izi = **uyarı**.

Edisyon × dönem (pasaj sayısı, değerlendirmedeki pasajlar):

| edisyon | Erken Cumhuriyet | Servet-i Fünun | Tanzimat |
|---|---|---|---|
| Anadolu Üniv. | 0 | 0 | 60 |
| TDK | 0 | 60 | 0 |
| YKY | 180 | 0 | 0 |
| YZ çevrimyazısı | 0 | 60 | 0 |
| diğer yayınevi | 0 | 0 | 60 |
| Ötüken | 0 | 0 | 13 |

**Sınanamayan gruplar** (yazar dışarıda doğrulama için en az 2 yazar gerekli): Anadolu Üniv.: 1 yazar; TDK: 1 yazar; YZ çevrimyazısı: 1 yazar; diğer yayınevi: 1 yazar; Ötüken: 1 yazar

**Sınanabilir edisyon grubu yok** (en az 2 yazarlı en az 2 grup gerekli); deney bu derlemde yapılamıyor.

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
| p_noktali_virgul | 0.795 | 1.647 | 0.853 | 0.711 |
| p_virgul | 9.168 | 6.996 | -2.172 | -0.573 |
| fw_ile | 0.000 | 0.333 | 0.333 | 0.403 |
| p_tirnak | 5.734 | 4.486 | -1.248 | -0.379 |
| fw_de_da | 0.578 | 1.127 | 0.548 | 0.366 |
| fw_pek | 0.200 | 0.344 | 0.144 | 0.319 |
| p_iki_nokta | 0.491 | 0.743 | 0.252 | 0.191 |
| ek_izafet | 0.756 | 1.162 | 0.406 | 0.171 |
| p_unlem | 0.884 | 0.617 | -0.267 | -0.146 |
| koken_diger | 0.684 | 0.506 | -0.177 | -0.135 |
| mattr | 0.908 | 0.903 | -0.005 | -0.126 |
| fw_gibi | 1.116 | 1.015 | -0.101 | -0.124 |

**Dönem tahmini** (ana LR, yazarın eserleri eğitim dışı; gerçek dönem: Servet-i Fünun). İki baskıda aynı tahmin: 7/9 pasaj.

| tahmin | eylul (Can Yayınları) | eylul_tdk (Türk Dil Kurumu 2024) |
|---|---|---|
| Erken Cumhuriyet | 5 | 4 |
| Servet-i Fünun | 4 | 4 |
| Tanzimat | 0 | 1 |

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
| fw_ise | 0.108 | 0.595 | 0.487 | 1.502 |
| fw_ile | 0.038 | 0.638 | 0.600 | 0.726 |
| fw_idi | 0.000 | 0.877 | 0.877 | 0.558 |
| fw_iken | 0.000 | 0.114 | 0.114 | 0.542 |
| p_tirnak | 1.948 | 0.284 | -1.664 | -0.506 |
| kelime_uzunlugu | 6.195 | 6.064 | -0.131 | -0.309 |
| fw_veya | 0.138 | 0.065 | -0.073 | -0.287 |
| p_virgul | 2.981 | 4.012 | 1.031 | 0.272 |
| uzun_kelime | 11.390 | 10.357 | -1.033 | -0.271 |
| p_noktali_virgul | 0.121 | 0.000 | -0.121 | -0.101 |
| mattr | 0.923 | 0.919 | -0.004 | -0.093 |
| cumle_uzunlugu | 32.081 | 32.625 | 0.544 | 0.067 |

**Dönem tahmini** (ana LR, yazarın eserleri eğitim dışı; gerçek dönem: Tanzimat). İki baskıda aynı tahmin: 10/15 pasaj.

| tahmin | araba_sevdasi (Can Yayınları 2019) | araba_sevdasi_ozgur (Özgür Yayınları) |
|---|---|---|
| Erken Cumhuriyet | 5 | 3 |
| Servet-i Fünun | 8 | 5 |
| Tanzimat | 2 | 7 |
