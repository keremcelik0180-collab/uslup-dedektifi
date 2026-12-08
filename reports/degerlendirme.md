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
