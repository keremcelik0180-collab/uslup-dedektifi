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
| Servet-i Fünun | Mehmet Rauf | 9 |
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
| cogunluk | 0.232 | 0.195 | 0.286 | 0.534 | 0.375 | 0.518 | 3/8 |
| lr | 0.397 | 0.312 | 0.421 | 0.534 | 0.395 | 0.372 | 3/8 |
| lr_noktalamasiz | 0.400 | 0.326 | 0.454 | 0.519 | 0.439 | 0.356 | 4/8 |
| agac | 0.365 | 0.300 | 0.403 | 0.525 | 0.404 | 0.390 | 3/8 |
| karakter | 0.336 | 0.267 | 0.491 | 0.573 | 0.491 | 0.438 | 3/8 |

## Karışıklık matrisi — `lr`

|  | Erken Cumhuriyet | Servet-i Fünun | Tanzimat |
|---|---|---|---|
| gerçek: Erken Cumhuriyet | 150 | 20 | 10 |
| gerçek: Servet-i Fünun | 22 | 10 | 37 |
| gerçek: Tanzimat | 27 | 41 | 20 |

## Yazar başına — `lr`

| yazar | gercek | oy | dogru | pasaj_dogrulugu | pasaj |
|---|---|---|---|---|---|
| Ahmet Mithat | Tanzimat | Erken Cumhuriyet | False | 0.077 | 13 |
| Halit Ziya Uşaklıgil | Servet-i Fünun | Tanzimat | False | 0.167 | 60 |
| Mehmet Rauf | Servet-i Fünun | Erken Cumhuriyet | False | 0.000 | 9 |
| Memduh Şevket Esendal | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.867 | 60 |
| Nabizade Nazım | Tanzimat | Servet-i Fünun | False | 0.283 | 60 |
| Recaizade Mahmut Ekrem | Tanzimat | Erken Cumhuriyet | False | 0.133 | 15 |
| Sabahattin Ali | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.817 | 60 |
| Sait Faik Abasıyanık | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.817 | 60 |

## En etkili 12 özellik (tüm veride LR, standartlaştırılmış katsayı; yorum içindir, skor değildir)

| özellik | Erken Cumhuriyet | Servet-i Fünun | Tanzimat | en_buyuk_mutlak |
|---|---|---|---|---|
| fw_ve | 1.510 | -1.933 | 0.423 | 1.933 |
| cumle_uzunlugu | -1.551 | 0.378 | 1.173 | 1.551 |
| p_virgul | 1.093 | 0.401 | -1.494 | 1.494 |
| ek_mekte | -0.662 | -0.477 | 1.139 | 1.139 |
| ek_izafet | -1.017 | 1.063 | -0.046 | 1.063 |
| fw_idi | -0.634 | -0.379 | 1.013 | 1.013 |
| p_uc_nokta | -0.848 | 0.590 | 0.258 | 0.848 |
| fw_yani | -0.003 | -0.723 | 0.726 | 0.726 |
| fw_ki | -0.557 | -0.033 | 0.589 | 0.589 |
| fw_dahi | -0.215 | -0.374 | 0.589 | 0.589 |
| koken_ar_fa | -0.582 | 0.449 | 0.133 | 0.582 |
| fw_o | -0.190 | 0.571 | -0.381 | 0.571 |
