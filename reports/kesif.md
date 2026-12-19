# Keşif analizleri — SONRADAN EKLENDİ (19 Ara 2026)

Ana sonuç değişmez (LR, tek pasaj). Buradaki karşılaştırmalar derlem dondurulduktan ve ana sonuç görüldükten sonra yapıldı; denenen her şey raporlandı. Çoklu karşılaştırma nedeniyle en iyi satır iyimser bir tahmindir. Üretim: `python -m uslup.kesif`.

## 1. Birden çok pasajı birleştirmek (aynı eser, katman dışı olasılık ortalaması)

| model | k pasaj | örnek | makro-F1 [%95 GA] | doğruluk | şans |
|---|---|---|---|---|---|
| lr | 1 | 565 | 0,606 [0,516–0,678] | 0,611 | 0,333 |
| agac | 1 | 565 | 0,775 [0,717–0,834] | 0,777 | 0,333 |
| karakter | 1 | 565 | 0,606 [0,426–0,762] | 0,625 | 0,333 |
| topluluk | 1 | 565 | 0,723 [0,644–0,785] | 0,727 | 0,333 |
| lr | 3 | 183 | 0,645 [0,506–0,730] | 0,656 | 0,333 |
| agac | 3 | 183 | 0,856 [0,812–0,910] | 0,858 | 0,333 |
| karakter | 3 | 183 | 0,658 [0,431–0,841] | 0,678 | 0,333 |
| topluluk | 3 | 183 | 0,845 [0,761–0,921] | 0,847 | 0,333 |
| lr | 5 | 105 | 0,739 [0,550–0,844] | 0,743 | 0,333 |
| agac | 5 | 105 | 0,883 [0,823–0,937] | 0,886 | 0,333 |
| karakter | 5 | 105 | 0,686 [0,433–0,868] | 0,705 | 0,333 |
| topluluk | 5 | 105 | 0,832 [0,723–0,911] | 0,838 | 0,333 |
| lr | 10 | 49 | 0,790 [0,513–0,883] | 0,796 | 0,333 |
| agac | 10 | 49 | 0,936 [0,896–0,979] | 0,939 | 0,333 |
| karakter | 10 | 49 | 0,700 [0,425–0,890] | 0,714 | 0,333 |
| topluluk | 10 | 49 | 0,915 [0,815–0,980] | 0,918 | 0,333 |

## 2. Dış metinler (derlemde olmayan açık Vikikaynak metinleri; ana LR tanımı)

Aşk-ı Memnu için model Halit Ziya'nın bütün pasajları çıkarılarak eğitildi (görülmemiş yazar). Vikikaynak baskısı bilinmiyor; derlemden bu yüzden dışlanmıştı → yalnız gösterge.

| eser | beklenen | pasaj | pasaj tahminleri | olasılık ortalamasıyla tek tahmin |
|---|---|---|---|---|
| ask_i_memnu | Servet-i Fünun | 157 | Erken Cumhuriyet 43, Servet-i Fünun 77, Tanzimat 37 | Servet-i Fünun |
| os_bomba | Millî Edebiyat (modelde sınıf yok) | 9 | Erken Cumhuriyet 9, Servet-i Fünun 0, Tanzimat 0 | Erken Cumhuriyet |
| os_kasagi | Millî Edebiyat (modelde sınıf yok) | 4 | Erken Cumhuriyet 4, Servet-i Fünun 0, Tanzimat 0 | Erken Cumhuriyet |
| os_kesik_biyik | Millî Edebiyat (modelde sınıf yok) | 7 | Erken Cumhuriyet 6, Servet-i Fünun 1, Tanzimat 0 | Erken Cumhuriyet |
