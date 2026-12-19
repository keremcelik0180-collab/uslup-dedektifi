# Üslup Dedektifi — Proje Planı (sürüm 2)

> Son güncelleme: **19 Aralık 2026** · Başvuru: **4 Ocak 2027**, sistem 17.30'da kapanır (16 gün) · Derlem dondurma: **20 Aralık** · İlk plan (7 Ara) git geçmişinde: `git show 433e7a2:PLAN.md`
> Bu sürüm, ilk planın 1–3. aşamaları bittikten sonra gerçek durum üzerine yeniden yazıldı.

## 0. Proje tek cümlede

Telif süresi dolmuş Türkçe edebî düzyazıdan bir pasajın **edebî dönemini**, öğrencinin anlayabileceği ölçülebilir
dil özelliklerinden (cümle uzunluğu, Arapça/Farsça kelime oranı, izafet, işlev sözcükleri…) **açıklanabilir** biçimde
tahmin eden bir model ve bunu öğreten çevrimdışı bir web uygulaması.

Araştırma sorusu: *Tanzimat, Servet-i Fünun ve Cumhuriyet düzyazısı, yazar tanınmadan (modelin hiç görmediği bir
yazar üzerinde) yalnız üslup özellikleriyle ne ölçüde ayırt edilebilir; ayrımı en çok hangi özellikler taşır?*

## 1. Nerede duruyoruz (19 Ara)

| İlk plandaki aşama | Durum |
|---|---|
| 0 — Ortam | ✅ Python 3.12, Node, git, GitHub (açık depo), Tesseract (Türkçe) |
| 1 — Derlem altyapısı | ✅ Vikikaynak, PDF, taranmış PDF (OCR), Word çevrimyazısı kaynakları; kamu malı kuralı, sadeleştirme filtresi, yinelenen pasaj ayıklama, eser bazlı düzeltme listesi. Yayınevi metinleri `data/yerel/` (git dışı) |
| 2 — Özellikler | ✅ 55 özellik, yazılı spesifikasyon (`shared/spec/`), TDK kökenli köken sözlüğü (sürüm 6, 777 girdi), Python + TypeScript eşdeğer (fixture'lar + anlık görüntü testi) |
| 3 — Değerlendirme | 🟡 Çalışıyor (17 Ara: 29 sn, tek komut): ana sonuç, şans düzeyi, noktalama/izafet/baskıya-duyarlı ablation'lar, edisyon tahmini, iki baskı karşılaştırması (Eylül Can↔TDK, Araba Sevdası Can↔Özgür). 19 Ara: eski/yeni iki sınıf, duyarlılık, tahmin gerekçeleri ve 4 şekil eklendi (`reports/sekiller/`) → Faz B tamam |
| 4 — Dışa aktarma | ✅ (19 Ara) `models/donem_lr_v1.json` + `web/src/lib/model.ts`; 200 pasajda Python = TS (olasılık 1e-9, gerekçe birebir) |
| 5 — Web | ⬜ Yalnız iskelet |
| — Başvuru raporu | 🟡 Taslak `reports/basvuru/rapor_taslak.md`: özet, yöntem, Tablo 1–2 hazır; öğrenci bölümleri ve bulgular yok |

**Derlem (22 metin dosyası, 2.755 pasaj; değerlendirmede yazar başına ≤ 60 pasaj):**

| Dönem | Yazar | Eser (baskı) | Kelime | Not |
|---|---|---|---|---|
| Tanzimat | Ahmet Mithat | Felâtun Bey (Ötüken, parça) | 2.300 | kısa (13 pasaj) |
| Tanzimat | Recaizade | Araba Sevdası (Özgür, tam metin) | 46.000 | Can parçası dışlandı (dili güncellemiş) |
| Tanzimat | Nabizade Nazım | Karabibik (Anadolu Üniv.) | 7.200 | |
| Tanzimat | Samipaşazade Sezai | Mihriban, Musahabe-i Edebiye (dergi) | 5.300 | YZ çevrimyazısı %0,80; 45 pasaj (17 Ara) |
| Servet-i Fünun | Halit Ziya | Mai ve Siyah 1–3. kısım | 69.900 | YZ çevrimyazısı (§4; 2. ve 3. kısım %1,7, kullanıcı kararıyla) |
| Servet-i Fünun | Mehmet Rauf | Eylül (TDK 2024, tam metin) | 69.900 | Can parçası dışlandı |
| Servet-i Fünun | Safvet Ziya | Salon Köşelerinde, 1–3. tefrika | 8.300 | YZ çevrimyazısı; 1. tefrika %1,49 kullanıcı kararıyla, 2.–3. %0,45; 97 pasaj |
| Servet-i Fünun | Tevfik Fikret | Vedia'dan Bir Parça, Tarlada, Meftur-ı Gayret (dergi) | 3.200 | YZ çevrimyazısı %0,89; 27 pasaj (17 Ara). "Es'ad Necîb" imzası danışmana |
| ~~Millî Edebiyat~~ | ~~Ahmet Hikmet~~ | ~~Çağlayanlar (OCR)~~ | — | 11 Ara: yazar Servet-i Fünun sayıldı, Çağlayanlar dışlandı |
| Erken Cumhuriyet | Esendal · S. Ali · Sait Faik | Otlakçı · Kuyucaklı Yusuf · Semaver (YKY) | 105.600 | |

Bekleyen: Çalıkuşu (OCR hazır; **1 Ocak 2027**'de kamu malı), Ömer Seyfettin (Vikikaynak; baskısı doğrulanmadı).

**Güncel sonuç (17 Ara, 3 dönem, 11 yazar, 565 pasaj; özellik sürümü 2, köken sözlüğü 1.042 girdi):** LR makro-F1 **0,606**
[%95 GA 0,516–0,678], yazar oylaması 9/11; noktalamasız 0,505 · izafetsiz 0,581 · baskıya duyarsız 0,442 [0,395–0,506] ·
karar ağacı 0,775 [0,717–0,834], 11/11 · karakter n-gram 0,606. Yanlış yazarlar (LR): Ahmet Mithat (→ EC), Sezai (→ SF).
Edisyon tahmini (YKY vs YZ çevrimyazısı) dönem artığında 0,631 (önceki 1,000; YZ artık iki dönemde) → hâlâ uyarı.
Ana model LR (Faz B'de sabit); ağacın sıçraması sonuca bakılarak model değiştirme gerekçesi değildir.
**İkinci soru ve duyarlılık (19 Ara, ana LR):** eski/yeni iki sınıf 0,729 [0,624–0,826], şans 0,483, 9/11 ·
tavan 30: 0,620 [0,505–0,724], 10/11 · tavan yok: 0,559 [0,478–0,622], 9/11 · YZ çevrimyazısız: Servet-i Fünun'da
yalnız Mehmet Rauf kalıyor → dönem düşüyor, Tanzimat ↔ Erken Cumhuriyet iki sınıf 0,782 [0,653–0,914], 6/6. Bu son
sonuç ana sonuçla karşılaştırılamaz (sınıf sayısı farklı); YZ çevrimyazısının Servet-i Fünun sonucuna etkisi bu
derlemle ayrıca ölçülemiyor → sınırlılık.

Önceki sonuç (11 Ara, 3 dönem, 9 yazar; özellik sürümü 2): LR makro-F1 **0,626** [%95 GA 0,502–0,733], yazar oylaması 7/9; şans
0,332. Noktalamasız 0,622 · izafetsiz 0,591 · baskıya duyarlı özellikler çıkarılınca 0,483 [0,357–0,610] · karar ağacı
0,553 · karakter n-gram 0,563. Yanlış yazarlar: Mehmet Rauf ve Recaizade (ikisi de → Erken Cumhuriyet).
**Açık uyarı:** edisyon tahmini (YKY vs YZ çevrimyazısı) dönem artığında 1,000 — edisyon dönemle çakışık olduğu için
yazar/edisyon ayrılamıyor. Eylül TDK'da ayrı "idi" az: Osmanlıca tefrika (1900) da büyük ölçüde bitişik yazıyor
(~%4 ayrı), TDK kalanları birleştirmiş (~%0,7) → `reports/eylul_osmanlica_idi.md`, §7.

İlk sonuç (8 Ara sabah, 8 yazar): 0,40 [0,31–0,42]; Tanzimat ile Servet-i Fünun ayrılamıyordu (veri azlığı).

## 2. Kapsam kararları

- **Sınıflar:** Tanzimat · Servet-i Fünun · Erken Cumhuriyet ana model. Millî Edebiyat, **en az 2 yazara** ulaşırsa
  eklenir (Ahmet Hikmet + Ömer Seyfettin'in doğrulanmış baskısı ya da Reşat Nuri). Fecr-i Âti kapsam dışı
  (telifsiz düzyazı yok denecek kadar az; raporda gerekçesiyle).
- **Tür:** yalnız roman + hikâye. Deneme/makale alınmaz (tür, dönemden güçlü sinyal verir).
- **Etiket birimi:** eser (yazarın ana döneminin dışında kalan eser alınmaz ya da ayrı karar).
- **Yazar sayısı kuralı:** bir dönem değerlendirmeye ancak ≥ 2 yazarla girer; raporda ≥ 3 hedeflenir. Az yazarlı
  sonuçlar güven aralığıyla ve "yüksek belirsizlik" notuyla verilir.
- **Derlem dondurma: 20 Aralık.** Ana sonuçlar dondurulmuş derlemle üretilir. Sonra gelen metinler (Çalıkuşu dahil)
  ana sonuçları değiştirmez; **modelin hiç görmediği dış test** ve web'deki Dedektif pasajları olarak kullanılır.

## 3. Rota

### Hızlandırılmış yol haritası (19 Ara → 4 Oca)

İlkeler: **iki paralel hat** (Claude kod ve analiz, kullanıcı rapor ve danışman); her gün sonunda çalışan ve
commit'lenmiş bir şey; 20 Ara'dan sonra derleme metin girmez; takılan iş bir günden fazla beklemez, kesme listesine
gider. Aşağıdaki fazların ayrıntısı ve "Bitti" ölçütleri geçerli; bu tablo sırayı ve tarihi belirler.

| Gün | Claude (kod, analiz) | Kullanıcı (rapor, danışman) | Gün sonu ölçütü |
|---|---|---|---|
| 19–20 Ara | ✅ (19 Ara) Faz A kapanışı: son `corpus build` + `evaluate`, `git tag derlem-v1` | Elinde metin varsa 20 Ara akşamına kadar gönder; yoksa dondur | Etiketli dondurma commit'i |
| 20–21 Ara | ✅ (19 Ara) Faz B: eski/yeni iki sınıf · duyarlılık (YZ çevrimyazısız, tavan 30 / sınırsız) · tahmin açıklaması · 4 grafik (`reports/sekiller/`) | Danışman görüşmesi (S2): "Claude seçti" etiketleri (Tevfik Fikret dahil), "Es'ad Necîb" imzası, YZ çevrimyazısı yöntemi | `evaluate` tüm tablo ve grafikleri üretir |
| 22–23 Ara | ✅ (19 Ara) Faz C: `models/donem_lr_v1.json` + TS tahmini, 200 pasajda Python = TS (1e-9) | Rapor: amaç, giriş, iş-zaman çizelgesi, kaynakça ilk sürüm | `pytest` + `vitest` yeşil |
| 24–25 Ara | Faz D-1: **Laboratuvar** (metin yapıştır → özellikler, tahmin, 3 gerekçe) | Giriş bölümünü bitir | Laboratuvar tarayıcıda çalışıyor |
| 26–27 Ara | Faz D-2: **Dedektif** (görülmemiş pasaj → öğrenci tahmini → model + ipucu) | Uygulamayı dene, geri bildirim | İki mod uçtan uca çalışıyor |
| 28 Ara | Ağsız build testi, ekran görüntüleri; rapor Bulgular taslağı (Tablo 4–6, Şekil 1–4) | Bulguları oku, soruları yaz | `npm run build` ağ kapalı çalışıyor |
| 29–30 Ara | Yöntem/bulgu son hâli, sayı tutarlılık kontrolü (`degerlendirme.md` ↔ rapor) | Sonuç ve tartışma, öneriler | Raporun tüm bölümleri dolu |
| 31 Ara | Danışman düzeltmelerini işle | **Danışman tam metni okur** | Düzeltme listesi |
| 1 Oca | Çalıkuşu dış test (rapora "ek"; ana sonuç değişmez) | Düzeltmeler | Ek tablo |
| 2 Oca | PDF'e dönüştürme, sayfa (2–20) ve özet (150–250 kelime) kontrolü | (İsteğe bağlı) ≤ 3 dk tanıtım videosu, ≤ 10 MB mp4 | PDF hazır |
| 3 Oca | Son kontrol (biçim, kaynakça, sayılar) | Danışman onayı | Onaylı PDF |
| 4 Oca | — | **Öğleden önce yükle** (17.30 kapanış, tampon) | Başvuru tamam |

**Kesme sırası** (gecikme olursa baştan kesilir): tanıtım videosu → karakter n-gram grafiği → Laboratuvar'daki
derlem dağılım grafiği → Dedektif ipucu cümleleri → Çalıkuşu dış testi. **Kesilmez:** ana sonuç ve güven aralığı,
şişirme kontrolleri (edisyon tahmini, ablation'lar, YZ'siz duyarlılık), sınırlılıklar bölümü, danışman onayı.

**Kararlar (19 Ara):** Millî Edebiyat ana modelden çıkarıldı (S3: 2. yazar bulunamadı; raporda gerekçeli).
Ahmet Hikmet, Faik Âli, Ali Ekrem, Cenap, Hüseyin Suat çevrimyazıları dondurmaya yetişmedi → Faz F (derlemi genişletme).

### Faz A — Derlemi tamamla (8–20 Ara) · sorumlu: kullanıcı (kitap) + Claude (işleme)

Öncelik sırası (yeni **yazar**, aynı yazarın yeni eserinden daha değerlidir; değerlendirme yazara göre):

1. ✅ **Mai ve Siyah'ın kalan kısımları** → Halit Ziya güçlenir. Gelince: aynı çevrimyazı kontrolü (§4).
2. ✅ (9 Ara) **Servet-i Fünun 3. yazar:** Safvet Ziya (*Salon Köşelerinde* 1. tefrika; sonraki tefrikalar gelirse güçlenir) ya da Ahmet Hikmet'in *Haristan ve Gülistan*'ı
   (o zaman Ahmet Hikmet'in etiketi eser bazında yeniden düşünülür). ~~Eylül'den daha fazla sayfa~~ ✅ TDK tam metin.
3. **Tanzimat'ı uzatmak:** Felâtun Bey ve Araba Sevdası'ndan orta/son sayfalar; Taaşşuk-ı Talat ve Fitnat
   (Can, açıklamalı orijinal); ya da yeni yazar (Fatma Aliye, Mizancı Murat).
4. **Millî Edebiyat:** Ömer Seyfettin'in Vikikaynak metinlerinin hangi baskıdan geldiğini doğrulamak (sayfa
   künyesi) → doğrulanırsa 2. yazar olur.

Kalite kapısı (her yeni metin): edisyon notu okunur, sadeleştirme yok, `works.csv` künyesi tam, rastgele 1 sayfa
gözle kontrol, `pytest` yeşil, `corpus build` dışlama raporu okunur.

**Bitti:** 20 Ara'da `corpus build` + `features derlem` + `evaluate` dondurulmuş derlemle çalışır; derlem özeti
`reports/`'ta; dondurma commit'i etiketlenir (`git tag derlem-v1`).

### Faz B — Değerlendirmeyi tamamla (10–22 Ara) · Claude

Analizler **şimdi** sabitleniyor (sonuçlara bakıp seçilmesin diye):

1. **Ana sonuç:** 3 (ya da 4) dönem, yazar dışarıda doğrulama; makro-F1 + yazar küme bootstrap GA; yazar başına
   doğruluk; yazar oylaması; karışıklık matrisi. Modeller: çoğunluk · LR · karar ağacı · karakter n-gram.
2. **İkinci soru (önceden belirlendi):** "eski (Tanzimat + Servet-i Fünun) / yeni (Cumhuriyet)" iki sınıflı aynı
   değerlendirme. İlk sonuçlara bakarak eklenmedi; dil sadeleşmesi ekseni zaten araştırma sorusunun parçası.
3. **Şişirme kontrolleri:**
   - Noktalama ablation'ı (var) · izafet/şapka gibi **yazım geleneğine bağlı** özellikler çıkarılmış ablation.
     ✅ (9 Ara) `lr_izafetsiz` (planlı) ve `lr_baskiya_duyarsiz` (**sonradan eklendi**: noktalama + izafet + ayrı/bitişik
     idi/imiş/ise/iken/ile). Raporda şans düzeyi satırı (`sans`, sınıf paylarına göre beklenen makro-F1) da var.
   - **Edisyon tahmini:** aynı özelliklerle *kaynak türünü* (yayınevi PDF'i / OCR / YZ çevrimyazısı) tahmin
     etmeye çalış; dönemden bağımsız yüksek başarı = uyarı. ✅ (8 Ara, `uslup/edition.py`) Uygulama: yazar
     dışarıda; yalnız ≥ 2 yazarlı edisyon grupları (şu an YKY 3, Can 2); `ham` ve `donem_artigi` (dönem
     ortalaması test yazarı hariç tüm yazarlardan çıkarılır); sabit LR C=1. Çoğunluk tabanı, sınıf başına
     duyarlılık ve yazar oylaması sütunları ilk çalıştırmadan sonra eklendi (gruplar çok dengesiz olduğu için).
   - **Duyarlılık:** YZ çevrimyazısı (Mai ve Siyah 1–3, Salon Köşelerinde) çıkarılınca; Ahmet Hikmet Servet-i Fünun sayılınca;
     yazar başına tavan 30 / 60 / sınırsız.
   - Felâtun Bey'in iki yayınevi baskısı (Ötüken / Can) aynı sayfalar: özellik farkı = saf edisyon etkisi.
     ✅ (8 Ara) Felâtun Bey yerine **Eylül Can ↔ TDK** yapıldı (`uslup/edition_pair.py`; kelime hizalama, eşli
     pasajlar, etki büyüklüğü, yazar hariç eğitilmiş LR ile tahmin uyuşması). `EDITION_PAIRS`'e çift eklenebilir.
4. **Açıklama:** her tahmin için en etkili 3 özellik (standartlaştırılmış değer × katsayı) ve Türkçe cümle
   şablonu (`shared/features.json` açıklamalarından).
5. **Grafikler** (`reports/`): karışıklık matrisi, özellik katsayıları, dönemlere göre 4–5 temel özelliğin dağılımı
   (kutu grafiği), yazar başına doğruluk.

**Bitti:** `python -m uslup.evaluate` tüm tablo ve grafikleri tek komutla, tohumla tekrarlanabilir üretir;
`reports/degerlendirme.md` rapora girecek bütün sayıları içerir; sızıntı testleri yeşil.

### Faz C — Model dışa aktarma + TS tahmini (20–24 Ara) · Claude

- Son LR (ölçekleyici + katsayılar + sözlük sürümü + özellik açıklamaları) → `models/donem_lr_v1.json`.
- TS'de tahmin; derlemden rastgele 200 pasajda Python ve TS olasılıkları 1e-9 içinde aynı (`vitest`).
- **Bitti:** `pytest` + `vitest` aynı fixture'larda yeşil; model JSON'u sürümlü.

### Faz D — Web MVP (23–31 Ara) · Claude, kullanıcı dener

- **Dedektif:** pasaj → öğrenci dönem seçer → doğru cevap + modelin tahmini + 3 ipucu. Pasajlar yalnız modelin
  eğitimde görmediği eserlerden (dış test: Çalıkuşu, sonradan gelen metinler) ya da her pasaj için onu görmemiş
  katman modelinden.
- **Laboratuvar:** metin yapıştır → özellik değerleri, derlem dağılımındaki yeri, tahmin + gerekçe.
- Çevrimdışı (ağ isteği yok; build sonrası testle doğrulanır). Kişisel veri alanı yok.
- **Bitti:** `npm run build` çıktısı ağ kapalıyken çalışıyor; iki mod uçtan uca elle denendi; ekran görüntüleri
  rapora hazır.

### Faz E — Başvuru raporu (26 Ara – 3 Oca) · kullanıcı + danışman yazar, Claude taslak ve kontrol

- Bölümler: amaç ve soru · yöntem (derlem ölçütleri, telif kuralı, özellikler, değerlendirme, sızıntı önlemleri) ·
  bulgular (tablo/grafik) · **sınırlılıklar** (az yazar, edisyon, OCR, YZ çevrimyazısı [Mai ve Siyah 2–3 %1,7 hata, kullanıcı kararıyla],
  Can baskıları derlemden çıkarıldı ama bulgu olarak raporlanır [Eylül ~%6,5, Araba Sevdası ~%8,7 kelime farkı; ek-fiil/edat
  birleştirme ve sözcük değiştirme — "dile müdahale etmedik" notlarına rağmen], telif nedeniyle eksik
  dönemler) · uygulama · kaynakça.
- Claude: yöntem ve bulgu taslağı `reports/` altında; sayıların `degerlendirme.md` ile tutarlılık kontrolü.
- 1 Ocak: Çalıkuşu dış test olarak eklenir, sonuç rapora "ek" olarak girer (ana sonuç değişmez).
- **Bitti:** 3 Ocak akşamı rapor danışmanda onaylı; 4 Ocak başvuru (1 gün tampon).

### Faz F — Başvurudan sonra

Karşılaştır modu → puan/seviye → PWA kurulumu → deney modülü (anonim katılımcı kodu, ön/son test, yerel depolama,
CSV; ad/e-posta **yok**) → etik/izin → sınıf deneyi → derlemi genişletme (daha çok yazar, Millî Edebiyat).

## 4. Yapay zekâ çevrimyazısı protokolü (8 Ara)

Osmanlıca baskıların Latin harfine çevrilmesi için YZ (Claude Opus 5.5) kullanıldı. Bu bir yöntem tercihidir ve
raporda açıkça yazılır. Koşullar:

- `works.csv` `edisyon` alanında çevrimyazıyı yapan model ve tarih yazılır.
- Her çevrimyazı tarama ile **en az 5 rastgele sayfada** kelime kelime karşılaştırılır; hata oranı `not`
  sütununa yazılır. Hata oranı %1'i aşarsa eser derleme girmez (`works.csv` `dışla` sütunu, dışlama raporunda görünür).
  Sonuçlar (rastgele sayfalar tohum 20261208): **Mai ve Siyah 1** s. 1, 18, 79, 45, 134 → 723 kelimede 4 hata
  (%0,55) → girer. **Mai ve Siyah 2** s. 149, 171, 222, 234, 278 → 834 kelimede 14 hata (%1,7; metinde 434 `[?]`
  işareti) ve **Mai ve Siyah 3** (Opus 5.5) s. 289, 323, 362, 374, 411 → 787 kelimede 13 hata (%1,7; s. 417–418
  el yazısı, alınmadı) ve **Salon Köşelerinde 1. tefrika** (Opus 5.5, 3 sayfa → 6 sütundan 5 rastgele sütun: 334a, 334b,
  335a, 336a, 336b) → 536 kelimede 8 hata (%1,49) → üçü de kural gereği girmemeliydi; **kullanıcı kararıyla istisna yapılıp derleme alındı** (§7). Raporda
  sınırlılık olarak yazılır; duyarlılık analizi her iki YZ çevrimyazısını da çıkararak yapılır.
- Sadeleştirme, kelime değiştirme yok: Arapça/Farsça kelimeler ve izafetler korunur.
- Duyarlılık analizi (Faz B-3): YZ çevrimyazılı eserler çıkarılınca sonuç raporlanır.
- Uygulama çalışırken YZ kullanmaz (bu yalnız derlem hazırlığı içindir).

## 5. Riskler

| Risk | Durum ve önlem |
|---|---|
| **R1 Telif** | Fecr-i Âti ve Cumhuriyet'in birçok yazarı telifli. Kural tek fonksiyonda, testli. Çalıkuşu 1 Ocak'a kadar derlem dışı |
| **R2 Edisyon karışması** (en büyük şişirme riski) | Kaynaklar dönemle bağlantılı: Cumhuriyet = YKY, Servet-i Fünun = YZ çevrimyazısı (2 yazar) + TDK (Rauf). 9 Ara: edisyon testi dönem artığında 1,000 (uyarı). Önlem: şapkasız sayım, noktalama/yazım ablation'ları, edisyon tahmini deneyi, Felâtun Bey iki baskı karşılaştırması |
| **R3 Az yazar** | Servet-i Fünun 3 (biri yalnız 20 pasaj), Millî Edebiyat 1 yazar. Sonuç yüksek varyanslı; GA ile dürüstçe verilir. Faz A'nın asıl amacı bu |
| **R4 Dengesizlik** | Cumhuriyet metinleri çok uzun. Yazar başına pasaj tavanı + dengeli sınıf ağırlığı |
| **R5 OCR ve çevrimyazı hataları** | Eser bazlı düzeltme listesi (`data/duzeltmeler.csv`), sayfa kontrolleri, §4 |
| **R6 Kaynak kıtlığı** | Kitap bulma kullanıcıda; öncelik listesi `KITAP_LISTESI.md`. 20 Ara dondurma tarihi bunu sınırlar |
| **R7 Zaman** | 16 gün kaldı. Günlük yol haritası ve kesme sırası §3 başında |

## 6. Açık sorular (kullanıcı / danışman)

- **S1 — Başvuru biçimi:** ✅ (16 Ara, çağrı metni) Tamamlanmış proje raporu: PDF, 2–20 sayfa, özet 150–250 kelime. Ek belge ve
  video (mp4, ≤ 3 dk, ≤ 10 MB) isteğe bağlı. Sistem 4 Ocak 17.30'da kapanır. Taslak: `reports/basvuru/rapor_taslak.md`.
- **S2 — Danışman onayı:** "Claude seçti" etiketleri (Nabizade Nazım, Esendal, Ahmet Hikmet, Reşat Nuri,
  Samipaşazade, Safvet Ziya — ölüm yılı 1929 da doğrulanmalı) ve YZ çevrimyazısı yönteminin danışmana gösterilmesi.
- **S3 — Millî Edebiyat:** ✅ (19 Ara) 2. yazar bulunamadı → ana modelden çıkarıldı; Çalıkuşu dış testte gösterilir.

## 7. Karar günlüğü

| Tarih | Karar |
|---|---|
| 7 Ara | Plan onaylandı; Vikikaynak öncelikli kaynak |
| 7 Ara | Ölüm yılları ve 12 yazarın dönemi danışmanla doğrulandı |
| 8 Ara | Belirsiz dönem seçimleri Claude'a devredildi ("Claude seçti" işaretli) |
| 8 Ara | Yayınevi metinleri `data/yerel/`'de, git dışında; depoda yalnız künye ve özellikler |
| 8 Ara | Oranlar 100 kelime başına; şapka sayılmaz; `-dı/-mış` v1'de yok; köken sözlüğü TDK'dan, katman başına yeniden |
| 8 Ara | Ahmet Hikmet → Millî Edebiyat (Çağlayanlar 1922) |
| 8 Ara | Mai ve Siyah: kullanıcı Claude Opus 5.5 ile çevrimyazı yaptırdı; §4 protokolü |
| 8 Ara | Değerlendirme yalnız ≥ 2 yazarlı dönemler; derlem 20 Ara'da dondurulur |
| 8 Ara | Mai ve Siyah 1 (Opus 5.5) §4 kontrolünü geçti (%0,55). Mai ve Siyah 2 (Sonnet 5.5) geçemedi (%1,7) ama **kullanıcı %1 kuralını bu eser için kaldırdı** → derlemde; sınırlılık + duyarlılık analizi. `works.csv`'ye genel amaçlı `dışla` sütunu eklendi (şu an boş) |
| 8 Ara | Edisyon tahmini: dönem artığıyla Can baskısı tanınamıyor (duyarlılık 0,17; yazar oylaması 3/5 = çoğunluk tabanı) → YKY/Can için dönemden bağımsız edisyon izi yok. YZ çevrimyazısı (tek yazar) bu deneyle sınanamıyor → duyarlılık analizi ve şapka/izafet ablation'ı şart |
| 8 Ara | Eylül iki baskı: Can metni TDK'ya göre kelimelerin ~%6,5'inde farklı; bir kısmı **kelime değişikliği** ("pederine"→"babasına", "irzâ"→"razı", "kenâr-ı vahdet"→"hâlî çöl") — Can'ın "dile müdahale etmedik" notuna rağmen kısmi sadeleştirme. En büyük özellik farkı noktalamada (noktalı virgül etki 0,70, virgül −0,56). Dönem tahmini 9 pasajın 8'inde iki baskıda aynı. Araba Sevdası (Can) için kullanıcı kararı: **derlemde kalır, raporda sınırlılık** olarak yazılır |
| 9 Ara | Kullanıcı Salon Köşelerinde için %1 kuralını uygulatmadı ("katsın"): derlemde. LR 0,639 [0,506–0,756], 7/9; baskıya duyarsız 0,521; şans 0,332. Edisyon testi sınanabilir oldu (YKY vs YZ): dönem artığı 1,000 → UYARI, ama edisyon dönemle tam çakışık, yazar/edisyon ayrılamıyor. Eylül TDK'da ayrı 'idi' yok denecek kadar az (17/68.728 kelime) → TDK baskısı birleştirmiş olabilir; Osmanlıca taramayla kontrol açık iş |
| 9 Ara | Salon Köşelerinde 1. tefrika (Safvet Ziya, Opus 5.5 çevrimyazısı, ≈1.900 kelime) geldi: §4 kontrolü 5 rastgele sütun, 536 kelimede 8 hata = %1,49 > %1 → şimdilik `dışla`; kullanıcı kararı bekleniyor. Safvet Ziya → Servet-i Fünun (Claude seçti) |
| 9 Ara | Eylül Osmanlıca tefrika taraması (Servet-i Fünun, 1900) geldi: 5 tohumlu sayfada ~51 bitişik, 2 ayrı ایدی (~%4). TDK 2024 baskısında bu iki ayrı 'idi'nin ikisi de birleştirilmiş ("ciddiyeti idi"→"ciddiyetiydi", "mi idi"→"miydi"). Sonuç: TDK'daki düşük oranın asıl nedeni yazarın yazımı; baskı müdahalesi küçük ama var (sınırlılık). Aynı dergi sayısındaki başka bir tefrika 'idi'yi ayrı yazıyor → bitişik yazım yazara özgü. Derlem değişmedi (tarama dönem metni olarak eklenmedi) |
| 9 Ara | YZ çevrimyazılarında 'idi' kontrolü: Mai ve Siyah (tohum 20261209; s. 109, 144–145, 188–189, 194–195, 338) ve Salon Köşelerinde (s. 334) taramalarıyla karşılaştırıldı; bakılan 15 ek-fiil vakasının hepsi taramayla aynı (ayrı→ayrı, bitişik→bitişik). Halit Ziya ve Safvet Ziya 'idi'yi gerçekten sık ayrı yazıyor; Rauf bitişik → fw_idi farkı üslup farkı, baskı/YZ izi değil |
| 9 Ara | servetifunundergisi.com'dan (Boğaziçi, açık lisans yok → yerel) 262 sayfa indirildi, eser başına PDF'te birleştirildi (`data/yerel/raw/servetifunun/birlesik/`). Öncelik: Salon Köşelerinde devam (53 s.), Sezai Mihriban (Tanzimat 4. yazar), Tevfik Fikret (SF yeni yazar). Ahmet Hikmet SF dönemi hikâyeleri (34 s.) ve Ali Ekrem (35 s.) için dönem etiketi danışmana sorulacak. Hüseyin Cahit telifli (2028). Çevrimyazıyı kullanıcı Opus ile yapacak; §4 protokolü geçerli. Ayrıntı: KITAP_LISTESI §5 |
| 9 Ara | Yazım ablation'ları: izafetsiz 0,570 (≈ LR 0,576 → tireli izafete dayanmıyor); noktalamasız 0,563; baskıya duyarlı tüm özellikler çıkarılınca 0,497 [0,344–0,636], şans 0,331, oylama yine 6/8 → sinyalin bir kısmı baskıya duyarlı özelliklerden, ama onlarsız da şansın üstünde (GA alt sınırı şansa yakın) |
| 8 Ara | Sonuç LR 0,576 [0,449–0,680]. Çoğunluk tabanı yazar dışarıda düzende yapısal olarak 0 → raporda şans düzeyi (1/3) de verilecek (sonradan eklendi, rapor biçimi). Tanzimat sonucu baskıların ayrı yazılan idi/ile/ise'yi korumasına duyarlı: sınırlılık |
| 8 Ara | Araba Sevdası: Özgür Yayınları baskısı (orijinal metin, köşeli ayraç açıklamalar silinir) tam metin derleme girdi. Can parçasıyla hizalama ~%8,7 farklı; Can "başlamış idi"→"başlamıştı", "ile"→"-la", "ise"→"-se" yapmış (fw_idi/fw_ile/fw_ise'yi doğrudan etkiler). Can parçası `dışla`; önceki "Araba Sevdası (Can) kalır" kararı bununla geçersiz. Köken sözlüğü sürüm 5 |
| 8 Ara | Mai ve Siyah 3 (Opus 5.5): §4 kontrolü %1,7; kullanıcı derlemde kalmasını onayladı (2. kısımla aynı istisna). Köken sözlüğü sürüm 4 |
| 8 Ara | Eylül: TDK 2024 baskısı (1901 ilk baskı esas, müdahalesiz, sözlük dipnotlu) tam metin derleme girdi; Can'ın 7 sayfalık parçası yinelenmesin diye `dışla`. Sonuç: edisyon tahmininde Can tek yazara indi → YKY dışında sınanabilir grup kalmadı. Köken sözlüğü sürüm 3 |
| 8 Ara | Köken sözlüğü adayları güncel derlemin 9 eserinden yeniden üretildi (dondurmadan önce, sonuçlara bakılmadan; sözlük sürüm notu) |
| 11 Ara | Kullanıcı kararı: **Ahmet Hikmet ve Ali Ekrem Servet-i Fünun yazarı.** Ahmet Hikmet'in dönemi Millî Edebiyat → Servet-i Fünun; Çağlayanlar (1922, sade dil) bu etiketle çeliştiği için `dışla` (Millî Edebiyat zaten tek yazarla değerlendirme dışıydı, sonuç değişmez). Ali Ekrem, Tevfik Fikret, Faik Âli authors.csv'ye eklendi (Fikret ve Faik Âli: Claude seçti). Metinleri §4 kontrolünden sonra girecek |
| 11 Ara | **Özellik sürümü 2 (sonuçlara bakılmadan):** `ek_mekte` eski imlalı `-mekde/-makda`'yı da sayar. Gerekçe: Opus çevrimyazıları kısmen eski imlalı (Mai ve Siyah 3'te 70 'mekde', 0 'mekte'); özellik yazım farkını ölçüyordu. LR 0,639 → 0,626 [0,502–0,733], 7/9; baskıya duyarsız 0,521 → 0,483. Diğer eski imla farkları (-dı/-tı, kitab/kitap) özellikleri neredeyse etkilemiyor (köken aramasında yumuşama kuralı var) |
| 11 Ara | Opus çevrimyazıları (Ahmet Hikmet 8, Fikret 3, Sezai 2, Faik Âli 3 dosya) geldi; eksik sayfaların çoğu sitede bulundu (sayfa kaydına bağlı değildi) → `birlesik_ek/` 14 PDF. Sitede de yok: 516 s.345, 289 s.36. §4 kontrolü tam set gelince |
| 11 Ara | Faik Âli'nin 3 hikâyesi (512, 419, 471) Opus'a iki kez bağımsız çevrildi → iki okuma, imla farkları eşitlendikten sonra bile kelimelerin ~%12–14'ünde ayrışıyor (harf düzeyinde %3–4); aralarında anlam değiştirenler var (istedim/istemedim, özene özene/uzun uzun). Üç sütunlu dergi taramaları Mai ve Siyah/Salon'dan (%1,5–1,7) belirgin zor → §4 kontrolünde %1 eşiğini geçmeleri beklenmiyor; karar kontrol sonucuna göre. Yeni gelen: Cenap Lâne-i Elhân, Hüseyin Suat Âmâ, Safvet Ziya Göksu Dönüşü; eksik sayfaları `birlesik_ek/`'e eklendi |
| 11 Ara | Yeni Servet-i Fünun çevrimyazıları §4 örneklemi (tohum 20261211, ön sonuç, < 500 kelime): Fikret ~%0,6, Sezai ~%4, Faik Âli ~%4, Ahmet Hikmet ~%8,6 (yeniden çevrilecek), Cenap/Suat örneklem küçük. Bulunan 13 hata `duzeltmeler.csv`'de; ham kopyalar `data/yerel/raw/elle/`. Opus'un sistematik طالغ → "tâli'" (doğrusu dalga/dalgın) hatası. Öncelik: KITAP_LISTESI §6 |
| 17 Ara | Opus çevrimyazıları (Fikret 3 hikâye, Sezai 2 metin, Salon 2.–3. tefrika) §4 kontrolünden geçti: Fikret 564 kelimede 5 hata %0,89, Sezai 628/5 %0,80, Salon 662/3 %0,45 (tohum 20261217); 13 düzeltme `duzeltmeler.csv`'de. 11 metin dosyası derleme girdi → 22 dosya, 2.755 pasaj, 11 yazar. Kod: `elle` kaynakları dergi sayfa işaretli düz metin (`plain_to_text`); `elle` + "YZ çevrimyazısı" edisyonu YZ grubuna. Köken sözlüğü yeniden kuruldu (1.042 girdi); TDK gövde tahmini turu 3 sa 19 dk sonra kullanıcı kararıyla yarıda kesildi, eksik kalan gövdeler "TDK'da yok" sayıldı. Sonuç LR 0,606 [0,516–0,678], 9/11; ağaç 0,553 → 0,775 (ana model değişmez). Fikret'in 2 hikâyesindeki "Es'ad Necîb" imzası danışmanla doğrulanacak |
| 19 Ara | Hızlandırılmış yol haritası (§3 başı): iki paralel hat, gün gün iş ve ölçüt, kesme sırası. Millî Edebiyat ana modelden çıkarıldı (S3); kalan Servet-i Fünun çevrimyazıları Faz F'ye. 4 Ocak yükleme öğleden önce |
| 19 Ara | Derlem donduruldu (`derlem-v1`). Faz B tamamlandı (analizler 9 Ara'da sabitlenmişti, sonuçlara bakılmadan): `sensitivity.py` (eski/yeni, YZ'siz, tavan 30/sınırsız; yalnız ana LR), `top_contributions` (her LR tahmini için en etkili 3 özellik, `gerekce` sütunu), `figures.py` (4 PNG). Ana sonuçlar değişmedi. YZ'siz analizde Servet-i Fünun tek yazara iniyor (bkz. §1) |
| 19 Ara | Faz C tamam: `python -m uslup.export` son LR'yi (C=0,01, 565 pasaj, tam köken sözlüğüyle; değilse hata) `models/donem_lr_v1.json`'a yazar; fixture `shared/fixtures/model_tahmin.json` yalnız özellik değerleri içerir (metin yok, telif). Köken sözlüğü sürümü 6 → 7 (17 Ara'daki yeniden kurulumda artırılmamıştı; içerik değişmedi) |
| 19 Ara | **SONRADAN EKLENDİ** keşif (`python -m uslup.kesif` → `reports/kesif.md`): ana sonuç değişmez, modele geri beslenmez. (1) Aynı eserden k pasajın katman dışı olasılık ortalaması, LR makro-F1: k=1 0,606 (ana sonucu birebir yeniden üretir) · 3 0,645 · 5 0,739 [0,550–0,844] · 10 0,790 [0,513–0,883]. Ağaç 0,775→0,936, karakter 0,606→0,700, üçünün topluluğu 0,723→0,915 (k=1→10); hepsi raporlandı, sonuca bakıp model değiştirilmedi. (2) Dış metinler: Aşk-ı Memnu, Halit Ziya çıkarılarak eğitilen LR'de pasajların %49'u SF (şans %33), ortalama olasılıkla SF; Ömer Seyfettin 3 hikâye (Millî Edebiyat, sınıf yok) 20 pasajın 19'u EC. Laboratuvar bu yüzden uzun metni derlemdeki gibi ≥ 60 kelimelik pasajlara böler ve LR olasılıklarını ortalar (`web/src/lib/lab.ts`, Python ile aynı bölme: `shared/fixtures/pasajlar.json`). Ağacın/topluluğun web'e alınması **kullanıcı/danışman kararı** (açıklanabilirlik ve sonradan seçim riski). |
| 19 Ara | Faz D-2 Dedektif (**kullanıcı kararı**): pasajlar Vikikaynak'taki Ömer Seyfettin hikâyeleri (Bomba, Kaşağı, Kesik Bıyık; 20 pasaj, Millî Edebiyat) + Aşk-ı Memnu (20 rastgele pasaj, tohum 2027, Servet-i Fünun). Baskıları bilinmiyor; kullanıcı "düzgün çeviri olduğu sürece baskı önemli değil" dedi — yalnız oyun pasajı, derlem ve ana sonuç değişmez. Öğrenci 4 seçenekten seçer (Millî Edebiyat dahil); model Millî Edebiyat'ı tanımadığını söyler ve o pasajlar model skoruna sayılmaz. Tahminler `python -m uslup.dedektif` → `models/dedektif_v1.json`: Ömer Seyfettin için tüm derlemle, Aşk-ı Memnu için Halit Ziya çıkarılarak eğitilen LR (görülmemiş yazar kuralı). Sonuç: ÖS 19/20 EC, AM 9/20 SF. |
