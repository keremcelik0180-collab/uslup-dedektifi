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
| lr | 0.401 | 0.342 | 0.437 | 0.549 | 0.435 | 0.359 | 3/8 |
| lr_noktalamasiz | 0.448 | 0.374 | 0.492 | 0.576 | 0.482 | 0.349 | 4/8 |
| agac | 0.372 | 0.322 | 0.463 | 0.558 | 0.461 | 0.395 | 3/8 |
| karakter | 0.338 | 0.267 | 0.495 | 0.576 | 0.493 | 0.441 | 3/8 |

## Karışıklık matrisi — `lr`

|  | Erken Cumhuriyet | Servet-i Fünun | Tanzimat |
|---|---|---|---|
| gerçek: Erken Cumhuriyet | 155 | 13 | 12 |
| gerçek: Servet-i Fünun | 25 | 9 | 35 |
| gerçek: Tanzimat | 32 | 35 | 21 |

## Yazar başına — `lr`

| yazar | gercek | oy | dogru | pasaj_dogrulugu | pasaj |
|---|---|---|---|---|---|
| Ahmet Mithat | Tanzimat | Erken Cumhuriyet | False | 0.077 | 13 |
| Halit Ziya Uşaklıgil | Servet-i Fünun | Tanzimat | False | 0.117 | 60 |
| Mehmet Rauf | Servet-i Fünun | Erken Cumhuriyet | False | 0.222 | 9 |
| Memduh Şevket Esendal | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.900 | 60 |
| Nabizade Nazım | Tanzimat | Servet-i Fünun | False | 0.283 | 60 |
| Recaizade Mahmut Ekrem | Tanzimat | Erken Cumhuriyet | False | 0.200 | 15 |
| Sabahattin Ali | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.800 | 60 |
| Sait Faik Abasıyanık | Erken Cumhuriyet | Erken Cumhuriyet | True | 0.883 | 60 |

## En etkili 12 özellik (tüm veride LR, standartlaştırılmış katsayı; yorum içindir, skor değildir)

| özellik | Erken Cumhuriyet | Servet-i Fünun | Tanzimat | en_buyuk_mutlak |
|---|---|---|---|---|
| fw_ve | 0.497 | -0.740 | 0.243 | 0.740 |
| p_virgul | 0.421 | 0.271 | -0.692 | 0.692 |
| ek_mekte | -0.309 | -0.330 | 0.639 | 0.639 |
| cumle_uzunlugu | -0.582 | 0.102 | 0.480 | 0.582 |
| koken_ar_fa | -0.582 | 0.393 | 0.189 | 0.582 |
| ek_izafet | -0.541 | 0.575 | -0.034 | 0.575 |
| fw_idi | -0.441 | -0.024 | 0.465 | 0.465 |
| fw_dahi | -0.089 | -0.225 | 0.314 | 0.314 |
| p_uc_nokta | -0.288 | 0.180 | 0.109 | 0.288 |
| fw_de_da | 0.193 | -0.286 | 0.093 | 0.286 |
| fw_su | -0.246 | 0.283 | -0.037 | 0.283 |
| fw_bile | 0.150 | -0.264 | 0.115 | 0.264 |
