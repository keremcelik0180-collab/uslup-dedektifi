# Değerlendirme raporu (otomatik üretildi: `python -m uslup.evaluate`)

Bölme: yazar dışarıda (leave-one-author-out), 9 katman. Yazar başına en çok 60 pasaj, tohum 2027. Güven aralığı: yazarların küme bootstrap'ı (2000 tekrar).

**Dışlanan dönemler:** yok

## Kullanılan pasajlar

| dönem | yazar | pasaj |
|---|---|---|
| Erken Cumhuriyet | Memduh Şevket Esendal | 60 |
| Erken Cumhuriyet | Sabahattin Ali | 60 |
| Erken Cumhuriyet | Sait Faik Abasıyanık | 60 |
| Servet-i Fünun | Halit Ziya Uşaklıgil | 60 |
| Servet-i Fünun | Mehmet Rauf | 60 |
| Servet-i Fünun | Safvet Ziya | 20 |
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
| cogunluk | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0/9 |
| lr | 0.626 | 0.502 | 0.733 | 0.638 | 0.657 | 0.208 | 7/9 |
| lr_noktalamasiz | 0.622 | 0.474 | 0.740 | 0.634 | 0.667 | 0.236 | 7/9 |
| lr_izafetsiz | 0.591 | 0.473 | 0.692 | 0.600 | 0.628 | 0.229 | 7/9 |
| lr_baskiya_duyarsiz | 0.483 | 0.357 | 0.610 | 0.499 | 0.540 | 0.240 | 7/9 |
| agac | 0.553 | 0.415 | 0.693 | 0.581 | 0.598 | 0.270 | 6/9 |
| karakter | 0.563 | 0.363 | 0.722 | 0.598 | 0.631 | 0.329 | 6/9 |
| sans | 0.332 | — | — | 0.333 | — | — | — |

## Karışıklık matrisi — `lr`

|  | Erken Cumhuriyet | Servet-i Fünun | Tanzimat |
|---|---|---|---|
| gerçek: Erken Cumhuriyet | 140 | 19 | 21 |
| gerçek: Servet-i Fünun | 43 | 75 | 22 |
| gerçek: Tanzimat | 36 | 23 | 74 |

## Yazar başına — `lr`

| yazar | gercek | oy | dogru | pasaj_dogrulugu | pasaj |
|---|---|---|---|---|---|
| Ahmet Mithat | Tanzimat | Tanzimat | True | 0.846 | 13 |
| Halit Ziya Uşaklıgil | Servet-i Fünun | Servet-i Fünun | True | 0.650 | 60 |
| Mehmet Rauf | Servet-i Fünun | Erken Cumhuriyet | False | 0.383 | 60 |
| Memduh Şevket Esendal | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.833 | 60 |
| Nabizade Nazım | Tanzimat | Tanzimat | True | 0.767 | 60 |
| Recaizade Mahmut Ekrem | Tanzimat | Erken Cumhuriyet | False | 0.283 | 60 |
| Sabahattin Ali | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.617 | 60 |
| Safvet Ziya | Servet-i Fünun | Servet-i Fünun | True | 0.650 | 20 |
| Sait Faik Abasıyanık | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.883 | 60 |

## En etkili 12 özellik (tüm veride LR, standartlaştırılmış katsayı; yorum içindir, skor değildir)

| özellik | Erken Cumhuriyet | Servet-i Fünun | Tanzimat | en_buyuk_mutlak |
|---|---|---|---|---|
| p_virgul | 0.385 | 0.503 | -0.888 | 0.888 |
| ek_izafet | -0.745 | 0.570 | 0.174 | 0.745 |
| fw_idi | -0.614 | -0.109 | 0.723 | 0.723 |
| p_noktali_virgul | -0.245 | 0.658 | -0.413 | 0.658 |
| p_iki_nokta | 0.224 | 0.254 | -0.478 | 0.478 |
| cumle_uzunlugu | -0.474 | 0.293 | 0.181 | 0.474 |
| koken_ar_fa | -0.443 | 0.342 | 0.101 | 0.443 |
| fw_icin | -0.122 | 0.433 | -0.312 | 0.433 |
| ek_mekte | -0.126 | -0.271 | 0.398 | 0.398 |
| fw_ki | -0.393 | 0.294 | 0.098 | 0.393 |
| fw_yani | -0.111 | -0.262 | 0.373 | 0.373 |
| fw_ise | 0.038 | -0.323 | 0.285 | 0.323 |

## Şişirme kontrolü — edisyon tahmini (Faz B-3)

Aynı 55 özellikle, yazar dışarıda, pasajın **edisyon grubu** tahmin edildi (`uslup/edition.py`). `ham`: özellikler olduğu gibi (dönemle karışık). `donem_artigi`: her özellikten pasajın döneminin eğitim ortalaması çıkarıldı; burada şansın belirgin üstü = dönemden bağımsız edisyon izi = **uyarı**.

Edisyon × dönem (pasaj sayısı, değerlendirmedeki pasajlar):

| edisyon | Erken Cumhuriyet | Servet-i Fünun | Tanzimat |
|---|---|---|---|
| Anadolu Üniv. | 0 | 0 | 60 |
| TDK | 0 | 60 | 0 |
| YKY | 180 | 0 | 0 |
| YZ çevrimyazısı | 0 | 80 | 0 |
| diğer yayınevi | 0 | 0 | 60 |
| Ötüken | 0 | 0 | 13 |

**Sınanamayan gruplar** (yazar dışarıda doğrulama için en az 2 yazar gerekli): Anadolu Üniv.: 1 yazar; TDK: 1 yazar; diğer yayınevi: 1 yazar; Ötüken: 1 yazar

| varyant | makro_f1 | dogruluk | duyarlilik_YKY | duyarlilik_YZ çevrimyazısı | yazar_oylama_dogru |
|---|---|---|---|---|---|
| cogunluk | 0.409 | 0.692 | 1.000 | 0.000 | 3/5 |
| ham | 0.821 | 0.850 | 0.906 | 0.725 | 5/5 |
| donem_artigi | 1.000 | 1.000 | 1.000 | 1.000 | 5/5 |

| varyant | yazar | dönem | gercek | oy | pasaj_dogrulugu | pasaj |
|---|---|---|---|---|---|---|
| ham | Halit Ziya Uşaklıgil | Servet-i Fünun | YZ çevrimyazısı | YZ çevrimyazısı | 0.767 | 60 |
| ham | Memduh Şevket Esendal | Erken Cumhuriyet | YKY | YKY | 0.883 | 60 |
| ham | Sabahattin Ali | Erken Cumhuriyet | YKY | YKY | 0.867 | 60 |
| ham | Safvet Ziya | Servet-i Fünun | YZ çevrimyazısı | YZ çevrimyazısı | 0.600 | 20 |
| ham | Sait Faik Abasıyanık | Erken Cumhuriyet | YKY | YKY | 0.967 | 60 |
| donem_artigi | Halit Ziya Uşaklıgil | Servet-i Fünun | YZ çevrimyazısı | YZ çevrimyazısı | 1.000 | 60 |
| donem_artigi | Memduh Şevket Esendal | Erken Cumhuriyet | YKY | YKY | 1.000 | 60 |
| donem_artigi | Sabahattin Ali | Erken Cumhuriyet | YKY | YKY | 1.000 | 60 |
| donem_artigi | Safvet Ziya | Servet-i Fünun | YZ çevrimyazısı | YZ çevrimyazısı | 1.000 | 20 |
| donem_artigi | Sait Faik Abasıyanık | Erken Cumhuriyet | YKY | YKY | 1.000 | 60 |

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
| p_noktali_virgul | 0.795 | 1.647 | 0.853 | 0.663 |
| p_virgul | 9.168 | 6.996 | -2.172 | -0.573 |
| fw_ile | 0.000 | 0.333 | 0.333 | 0.401 |
| p_tirnak | 5.734 | 4.486 | -1.248 | -0.383 |
| fw_de_da | 0.578 | 1.127 | 0.548 | 0.369 |
| fw_pek | 0.200 | 0.344 | 0.144 | 0.304 |
| p_iki_nokta | 0.491 | 0.743 | 0.252 | 0.188 |
| ek_izafet | 0.756 | 1.162 | 0.406 | 0.172 |
| p_unlem | 0.884 | 0.617 | -0.267 | -0.147 |
| mattr | 0.908 | 0.903 | -0.005 | -0.126 |
| fw_gibi | 1.116 | 1.015 | -0.101 | -0.126 |
| koken_diger | 0.684 | 0.506 | -0.177 | -0.120 |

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
| fw_ise | 0.108 | 0.595 | 0.487 | 1.518 |
| fw_ile | 0.038 | 0.638 | 0.600 | 0.723 |
| fw_idi | 0.000 | 0.877 | 0.877 | 0.565 |
| fw_iken | 0.000 | 0.114 | 0.114 | 0.554 |
| p_tirnak | 1.948 | 0.284 | -1.664 | -0.511 |
| kelime_uzunlugu | 6.195 | 6.064 | -0.131 | -0.310 |
| fw_veya | 0.138 | 0.065 | -0.073 | -0.294 |
| p_virgul | 2.981 | 4.012 | 1.031 | 0.272 |
| uzun_kelime | 11.390 | 10.357 | -1.033 | -0.268 |
| p_noktali_virgul | 0.121 | 0.000 | -0.121 | -0.094 |
| mattr | 0.923 | 0.919 | -0.004 | -0.093 |
| cumle_uzunlugu | 32.081 | 32.625 | 0.544 | 0.068 |

**Dönem tahmini** (ana LR, yazarın eserleri eğitim dışı; gerçek dönem: Tanzimat). İki baskıda aynı tahmin: 10/15 pasaj.

| tahmin | araba_sevdasi (Can Yayınları 2019) | araba_sevdasi_ozgur (Özgür Yayınları) |
|---|---|---|
| Erken Cumhuriyet | 6 | 3 |
| Servet-i Fünun | 7 | 5 |
| Tanzimat | 2 | 7 |
