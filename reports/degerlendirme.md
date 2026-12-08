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
| Tanzimat | Recaizade Mahmut Ekrem | 15 |

## Modeller

- `cogunluk`: Çoğunluk sınıfı (taban çizgisi)
- `lr`: Lojistik regresyon, 55 açıklanabilir özellik
- `lr_noktalamasiz`: Lojistik regresyon, noktalama özellikleri çıkarılmış (edisyon ablation'ı)
- `agac`: Karar ağacı, 55 özellik
- `karakter`: Karakter 2–4-gram TF-IDF + lojistik regresyon

## Sonuçlar (pasaj düzeyi; yazar oylaması ayrı sütunda)

| model | makro_f1 | f1_alt_%95 | f1_ust_%95 | dogruluk | yazar_dogrulugu_ort | yazar_dogrulugu_std | yazar_oylama_dogru |
|---|---|---|---|---|---|---|---|
| cogunluk | 0.211 | 0.182 | 0.231 | 0.464 | 0.375 | 0.518 | 3/8 |
| lr | 0.416 | 0.334 | 0.501 | 0.521 | 0.448 | 0.341 | 4/8 |
| lr_noktalamasiz | 0.403 | 0.348 | 0.473 | 0.500 | 0.433 | 0.314 | 3/8 |
| agac | 0.494 | 0.397 | 0.586 | 0.557 | 0.517 | 0.291 | 6/8 |
| karakter | 0.349 | 0.240 | 0.467 | 0.492 | 0.466 | 0.391 | 4/8 |

## Karışıklık matrisi — `lr`

|  | Erken Cumhuriyet | Servet-i Fünun | Tanzimat |
|---|---|---|---|
| gerçek: Erken Cumhuriyet | 147 | 22 | 11 |
| gerçek: Servet-i Fünun | 44 | 47 | 29 |
| gerçek: Tanzimat | 55 | 25 | 8 |

## Yazar başına — `lr`

| yazar | gercek | oy | dogru | pasaj_dogrulugu | pasaj |
|---|---|---|---|---|---|
| Ahmet Mithat | Tanzimat | Erken Cumhuriyet | False | 0.154 | 13 |
| Halit Ziya Uşaklıgil | Servet-i Fünun | Servet-i Fünun | True | 0.483 | 60 |
| Mehmet Rauf | Servet-i Fünun | Erken Cumhuriyet | False | 0.300 | 60 |
| Memduh Şevket Esendal | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.950 | 60 |
| Nabizade Nazım | Tanzimat | Erken Cumhuriyet | False | 0.067 | 60 |
| Recaizade Mahmut Ekrem | Tanzimat | Servet-i Fünun | False | 0.133 | 15 |
| Sabahattin Ali | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.633 | 60 |
| Sait Faik Abasıyanık | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.867 | 60 |

## En etkili 12 özellik (tüm veride LR, standartlaştırılmış katsayı; yorum içindir, skor değildir)

| özellik | Erken Cumhuriyet | Servet-i Fünun | Tanzimat | en_buyuk_mutlak |
|---|---|---|---|---|
| p_virgul | 0.143 | 0.182 | -0.325 | 0.325 |
| fw_idi | -0.189 | -0.072 | 0.261 | 0.261 |
| ek_mekte | -0.120 | -0.137 | 0.257 | 0.257 |
| p_noktali_virgul | -0.134 | 0.245 | -0.111 | 0.245 |
| ek_izafet | -0.244 | 0.209 | 0.035 | 0.244 |
| koken_ar_fa | -0.215 | 0.110 | 0.105 | 0.215 |
| cumle_uzunlugu | -0.209 | 0.059 | 0.150 | 0.209 |
| fw_icin | -0.114 | 0.192 | -0.078 | 0.192 |
| fw_dahi | -0.063 | -0.106 | 0.168 | 0.168 |
| fw_o | -0.049 | 0.158 | -0.109 | 0.158 |
| fw_ki | -0.133 | 0.054 | 0.078 | 0.133 |
| p_tirnak | -0.092 | 0.120 | -0.029 | 0.120 |

## Şişirme kontrolü — edisyon tahmini (Faz B-3)

Aynı 55 özellikle, yazar dışarıda, pasajın **edisyon grubu** tahmin edildi (`uslup/edition.py`). `ham`: özellikler olduğu gibi (dönemle karışık). `donem_artigi`: her özellikten pasajın döneminin eğitim ortalaması çıkarıldı; burada şansın belirgin üstü = dönemden bağımsız edisyon izi = **uyarı**.

Edisyon × dönem (pasaj sayısı, değerlendirmedeki pasajlar):

| edisyon | Erken Cumhuriyet | Servet-i Fünun | Tanzimat |
|---|---|---|---|
| Anadolu Üniv. | 0 | 0 | 60 |
| Can | 0 | 0 | 15 |
| TDK | 0 | 60 | 0 |
| YKY | 180 | 0 | 0 |
| YZ çevrimyazısı | 0 | 60 | 0 |
| Ötüken | 0 | 0 | 13 |

**Sınanamayan gruplar** (yazar dışarıda doğrulama için en az 2 yazar gerekli): Anadolu Üniv.: 1 yazar; Can: 1 yazar; TDK: 1 yazar; YZ çevrimyazısı: 1 yazar; Ötüken: 1 yazar

**Sınanabilir edisyon grubu yok** (en az 2 yazarlı en az 2 grup gerekli); deney bu derlemde yapılamıyor.

## Şişirme kontrolü — aynı metnin iki baskısı (Faz B-3)

`eylul (Can Yayınları)` ↔ `eylul_tdk (Türk Dil Kurumu 2024)`: aynı sayfalar kelime düzeyinde hizalandı (`uslup/edition_pair.py`). A: 1472 kelime; farklı kelime grubu: 64 (yaklaşık 96 kelime, %6.5). Ayrıntı: `reports/edisyon_cift_degisiklikler.csv`.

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
| p_noktali_virgul | 0.795 | 1.647 | 0.853 | 0.698 |
| p_virgul | 9.168 | 6.996 | -2.172 | -0.563 |
| fw_ile | 0.000 | 0.333 | 0.333 | 0.406 |
| p_tirnak | 5.734 | 4.486 | -1.248 | -0.397 |
| fw_de_da | 0.578 | 1.127 | 0.548 | 0.353 |
| fw_pek | 0.200 | 0.344 | 0.144 | 0.336 |
| p_iki_nokta | 0.491 | 0.743 | 0.252 | 0.190 |
| ek_izafet | 0.756 | 1.162 | 0.406 | 0.178 |
| p_unlem | 0.884 | 0.617 | -0.267 | -0.174 |
| mattr | 0.908 | 0.903 | -0.005 | -0.128 |
| fw_gibi | 1.116 | 1.015 | -0.101 | -0.118 |
| p_uc_nokta | 1.313 | 1.093 | -0.220 | -0.115 |

**Dönem tahmini** (ana LR, yazarın eserleri eğitim dışı; gerçek dönem: Servet-i Fünun). İki baskıda aynı tahmin: 8/9 pasaj.

| tahmin | eylul (Can Yayınları) | eylul_tdk (Türk Dil Kurumu 2024) |
|---|---|---|
| Erken Cumhuriyet | 5 | 5 |
| Servet-i Fünun | 4 | 3 |
| Tanzimat | 0 | 1 |
