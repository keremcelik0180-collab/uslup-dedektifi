# Üslup Dedektifi — Proje Planı

> Durum: **TASLAK — onay bekliyor.** Onaydan sonra CLAUDE.md yazılacak ve Aşama 0'a geçilecek.
> Bugün: 7 Aralık 2026 · Başvuru: **4 Ocak 2027** → yaklaşık **4 hafta** (yılbaşı dahil).

## 0. Özet ve gerçekçi kapsam

4 haftada her şeyi bitirmek mümkün değil. Plan iki ufka bölündü:

| Ufuk | Hedef |
|---|---|
| **4 Ocak'a kadar (P0)** | Kaynaklı, lisans gerekçeli derlem · test edilmiş özellik çıkarımı · sızıntıya dayanıklı değerlendirme + rapor tablo/grafikleri · JSON model + Python/TS eşdeğerlik testleri · çevrimdışı web MVP (Dedektif + Laboratuvar) |
| **4 Ocak'a kadar (P1, zaman kalırsa)** | Karşılaştır modu, puan/seviye sistemi, PWA kurulumu |
| **Başvurudan sonra (P2)** | Deney modülü (katılımcı kodu, ön/son test, CSV), etik/izin süreci, sınıf deneyi, derlemin genişletilmesi |

Deney modülünü en sona koyan kendi sıralaman zaten buna uyuyor. Ama **başvuru raporunun deney sonuçlarını içermesi gerekiyorsa** bu plan çöker. Bkz. Açık Soru S1.

## 1. Depo yapısı

```
Üslup/
├── PLAN.md, CLAUDE.md, README.md, LICENSE(lar)
├── data/
│   ├── raw/<kaynak>/<eser_id>.*      # indirildiği gibi, asla elle düzenlenmez
│   ├── processed/<eser_id>.txt       # normalize edilmiş metin
│   ├── authors.csv                   # yazar, doğum, ölüm, ölüm_kaynağı, dönem, dönem_onay, not
│   ├── works.csv                     # eser_id, yazar, eser, yıl, tür, kaynak_url, edisyon, lisans, sha256
│   └── corpus.csv                    # pasaj_id, eser_id, yazar, eser, yıl, dönem, tür, kaynak_url, metin
├── shared/                           # Python ve TS'nin ORTAK tek doğruluk kaynağı
│   ├── lexicons/                     # işlev sözcükleri, köken sözlüğü (+ kaynakça)
│   └── fixtures/                     # özellik eşdeğerlik testleri: girdi metin → beklenen JSON
├── analysis/                         # Python 3.12 paketi (uslup), pytest
├── models/                           # dışa aktarılan model JSON'ları (sürümlü)
├── reports/                          # tablolar (CSV/Markdown), grafikler (PNG/SVG)
└── web/                              # Vite + TypeScript + Svelte, PWA, çevrimdışı
```

`corpus.csv`'ye senin belirttiğin sütunlara ek olarak `pasaj_id`, `eser_id` ve (works.csv üzerinden) `edisyon`/`lisans` ekliyorum; gruplu bölme ve sızıntı kontrolü için gerekli.

## 2. Aşamalar ve "bitti" ölçütleri

### Aşama 0 — Ortam (7–8 Ara)
Bu makinede şu an **Python, Node ve git kurulu değil** (yalnız Windows Store kısayolu var).
- Kur: Python 3.12, Node LTS, git (`winget` ile; komutları vereceğim, kurulumu sen onaylarsın).
- `git init`, `.gitignore`, `analysis/` için `pyproject.toml` + sanal ortam, boş pytest.
- **Bitti:** `pytest` (0 test, yeşil) ve `npm run build` (boş Svelte iskeleti) çalışıyor; ilk commit atıldı.

### Aşama 1 — Derlem altyapısı + 2 dönemlik pilot (8–14 Ara)
- `authors.csv` / `works.csv` şeması ve doğrulayıcı: ölüm yılı yoksa, kamu malı gerekçesi yoksa ya da `dönem_onay ≠ evet` ise eser derleme **girmez** (hata değil, raporlanan dışlama).
- Kamu malı kuralı (FSEK md. 27, ölümü izleyen yıldan itibaren 70 yıl): 2027 başında ölüm yılı **≤ 1956** olan yazarlar. Kural kodda tek bir fonksiyonda, testli.
- İndirme betiği (önerilen kaynak: tr.wikisource / Vikikaynak; lisans her eser için kaydedilir), ham dosya + sha256.
- Normalizasyon: Unicode NFC, tırnak/tire birleştirme, sayfa numarası/dipnot temizliği. **Şapkalı harfler (â, î, û) korunur**, ama ayrıca şapkasız bir görünüm de üretilir (bkz. Risk R2).
- Pasaj bölme: aynı eser içinde ardışık paragraflar birleştirilerek **min. ~60 kelimelik** pasajlar; çok kısa diyalog satırları tek başına örnek olmaz.
- Pilot: **Tanzimat vs Servet-i Fünun**, her birinden en az 3 yazar (etiketler danışman onaylı).
- **Bitti:** `python -m uslup.corpus build` sıfırdan `corpus.csv` üretiyor; şema/lisans/yinelenen-pasaj testleri yeşil; yazar başına pasaj sayısı tablosu `reports/`'ta.

### Aşama 2 — Özellikler + testler (14–20 Ara)
Her özellik için Türkçe açıklama (ne ölçer, edebî karşılığı, sınırı) `shared/features.json` içinde tutulur; hem rapor hem web arayüzü buradan okur.

| Özellik grubu | Ne ölçer |
|---|---|
| Ort. cümle uzunluğu (kelime), ort. kelime uzunluğu (harf) | Cümle karmaşıklığı; Servet-i Fünun'un uzun, iç içe cümleleri vs. sade dil |
| Type-token oranı (sabit pencereli, MATTR) | Söz varlığı zenginliği; ham TTR metin uzunluğuna bağlı olduğu için pencereli |
| Noktalama dağılımı (1000 karakterde `, ; : … ! ? — "`) | Anlatım ritmi, diyalog yoğunluğu, ünlem/soru kullanımı |
| İşlev sözcükleri (ve, ile, ki, de/da, bu, şu, gibi, için, fakat, lâkin, zira, çünkü, ...) | Konudan bağımsız üslup izi; "lâkin/zira" → "fakat/çünkü" geçişi |
| Arapça/Farsça kökenli kelime oranı | Sözlük eşleşmesi + ek sezgileri (-iyet, -âne, -hâne, izafet -ı/-i bağlantısı, Arapça çoğul kalıpları) |
| Tamlama/ek örüntüleri | Farsça izafet (`ziya-yı şems` / `ziyâ-i`), Türkçe tamlama, -mekte/-makta, -dı/-mış oranları |

- Köken sözlüğü küçük ve **belgeli** olacak: her girdinin kaynağı (ör. TDK Güncel Türkçe Sözlük köken bilgisi) yazılı; sezgisel kuralların ayrı ayrı yanlış-pozitif örnekleri test edilir.
- Türkçe büyük/küçük harf (`İ/i`, `I/ı`) ve kelime bölme kuralları **tek bir yazılı spesifikasyonda** tanımlanır; Python ve TS bu spesifikasyonu uygular.
- *8 Ara uygulama notları:* Oranlar 1000 karakter yerine **100 kelime başına** (öğrenciye "100 kelimede 8 virgül" diye anlatılabilir; kelime uzunluğundan bağımsız). Şapka özellik değildir: tüm sayımlar şapkasız yapılır (edisyon riski R2). Köken sözlüğü TDK Güncel Türkçe Sözlük'ün "lisan" alanından kuruldu; adaylar dönem etiketine bakılmadan her eserin en sık 300 kelimesinden seçildi ve hangi eserden geldikleri `data/koken_adaylar.csv`'de — Aşama 3'te her katmanda sözlük yalnız eğitim eserlerinin adaylarıyla yeniden kurulacak. İşlev sözcükleri köken sayımına girmez. `-dı/-mış` ayrımı biçimbilimsel belirsizlik yüzünden v1'de yok. Tanımlar: `shared/spec/metin_kurallari.md`, `shared/spec/ozellikler.md`.
- **Bitti:** `shared/fixtures/` altında en az 30 elle doğrulanmış girdi (kenar durumları: kesme işareti, şapka, kısaltma, üç nokta, rakam, boş metin); Python testleri yeşil; her özellik açıklaması yazılı.

### Aşama 3 — Değerlendirme (20–27 Ara) — en önemli aşama
- **Bölme:** Leave-one-author-out (`LeaveOneGroupOut`, grup = yazar). Yazar grubu eseri de kapsadığı için aynı eser asla iki tarafa düşmez. Her katmanda bunu **doğrulayan bir assert/test** var.
- **Modeller:** çoğunluk sınıfı baseline · lojistik regresyon · karar ağacı · karakter n-gram (TF-IDF + lojistik regresyon).
- **Sızıntıya karşı kurallar (otomatik kontrollü):**
  - Ölçekleyici, TF-IDF sözlüğü, özellik seçimi yalnızca eğitim katmanında `fit` edilir (`Pipeline` içinde).
  - Hiperparametre seçimi **iç içe** gruplu doğrulama ile; dış test yazarı hiç görülmez.
  - Yinelenen / neredeyse yinelenen pasaj tespiti (aynı metin iki kaynaktan, antoloji alıntısı).
  - Yazar başına pasaj sayısına üst sınır veya ağırlıklandırma: üretken bir yazar sonucu domine etmesin.
  - Köken sözlüğü ve işlev sözcüğü listesi test sonuçlarına bakılarak **değiştirilmez**; değişirse sürüm notu düşülür.
- **Şişirme kontrolleri:** (a) "edisyon tahmini" deneyi: model kaynağı/yayıncıyı tahmin edebiliyorsa uyarı; (b) şapka/noktalama özellikleri çıkarılmış ablation; (c) yazar başına doğruluk; (d) pasaj düzeyi + yazar düzeyi (oylama) sonuçları ayrı ayrı.
- **Çıktılar:** makro-F1 (katmanlar arası ortalama ± std ve bootstrap güven aralığı), karışıklık matrisi, model karşılaştırma tablosu, özellik önem grafiği → `reports/`.
- **Açıklama:** her tahmin için en etkili 3 özellik = (standartlaştırılmış değer × katsayı) katkısı, Türkçe şablonla: *"Ortalama cümle uzunluğu 31 kelime (derlem ortalaması 18) → Servet-i Fünun yönünde güçlü kanıt."*
- *8 Ara ilk çalıştırma notları:* Yalnız ≥ 2 yazarlı dönemler değerlendirilir (Millî Edebiyat şimdilik tek yazar → dışarıda). Katman başına tek yazar = tek sınıf olduğundan makro-F1 birleştirilmiş tahminlerden, güven aralığı yazar küme bootstrap'ından. Köken sözlüğü katman başına eğitim eserlerinin adaylarından kurulur (`fold_lexicon`). İlk sonuç: LR makro-F1 0,40 [0,31–0,42], taban 0,23; Erken Cumhuriyet ayrılıyor, Tanzimat/Servet-i Fünun ayrılamıyor — Servet-i Fünun'da 2 yazar, biri 9 pasaj. Darboğaz model değil veri. Grafikler ve "edisyon tahmini" deneyi henüz yok.
- **Bitti:** `python -m uslup.evaluate` tek komutla tüm tablo/grafikleri yeniden üretiyor; sızıntı testleri yeşil; sonuçlar rastgele tohumla tekrarlanabilir.

### Aşama 4 — Dışa aktarma + TS eşdeğerliği (26–29 Ara)
- Lojistik regresyon (+ ölçekleyici parametreleri, özellik açıklamaları, sözlükler) → `models/period_lr_vN.json`.
- TS'de özellik çıkarımı ve tahmin; `shared/fixtures` üzerinde Python ile **birebir** aynı özellikler (kayan nokta için 1e-9 tolerans) ve aynı olasılıklar.
- **Bitti:** `vitest` + `pytest` aynı fixture'larda yeşil; derlemden rastgele 200 pasajda Python ve TS tahminleri %100 aynı.

### Aşama 5 — Web MVP (29 Ara – 3 Oca)
- **Dedektif:** pasaj göster → dönem seç → doğru cevap + 3 ipucu ve gerekçe. Pasajlar yalnızca **test katmanında kalan** yazarlardan veya derlem dışı tutulmuş eserlerden (öğrenci modelin ezberlediği metni görmesin).
- **Laboratuvar:** metin yapıştır → özellik değerleri, derlem dağılımı üzerinde konumu, tahmin + gerekçe.
- Tamamen çevrimdışı; ağ isteği yok (build sonrası test ile doğrulanır).
- **Bitti:** `npm run build` çıktısı ağ kapalıyken çalışıyor; iki mod uçtan uca elle test edildi.

### Aşama 6 — P1/P2 (başvurudan sonra, sırayla)
Karşılaştır modu → puan/seviye → PWA → deney modülü (anonim katılımcı kodu, ön/son test, yerel depolama, CSV dışa aktarma; ad/e-posta alanı **yok**) → sınıf deneyi.

## 3. Haftalık takvim

| Hafta | Tarih | Teslim |
|---|---|---|
| 1 | 7–14 Ara | Aşama 0 + 1 (pilot derlem); **etiket listesi danışmana gider** |
| 2 | 14–20 Ara | Aşama 2; danışman onaylı etiketlerle derlem 4–5 döneme genişler |
| 3 | 20–27 Ara | Aşama 3; rapor tablo/grafikleri |
| 4 | 26 Ara – 3 Oca | Aşama 4 + 5; rapor için yöntem/sonuç metni taslağı |
| — | 4 Oca | Başvuru (1 gün tampon) |

Kritik yol: **danışman onayı**. Etiketler 14 Aralık'a kadar dönmezse Aşama 3 tam derlemle yapılamaz; pilotla devam edilir.

## 4. Riskler

- **R1 — Telif:** Fecr-i Âti ve erken Cumhuriyet'in birçok önemli düzyazı yazarı 1956'dan sonra öldü (ör. Yakup Kadri, Refik Halit, Halide Edib, Peyami Safa). Bu dönemler az yazarla temsil edilebilir; yazar sayısı < 3 olan dönem LOAO'da güvenilir değerlendirilemez.
- **R2 — Edisyon karışıklığı (büyük şişirme riski):** Aynı dönemin metinleri aynı yayınevinden/transkripsiyondan geliyorsa model dönemi değil **yayıncıyı** öğrenir (şapka kullanımı, noktalama, imla). **Sadeleştirilmiş** baskılar Arapça/Farsça oranını tamamen bozar → yalnızca aslına sadık transkripsiyonlar alınır, edisyon her eser için kaydedilir.
- **R3 — Dönem = yazar karışması:** Az yazar varken model yazarı tanıyıp dönemi "doğru" bulabilir. LOAO bunu engeller; ama sonuç yazar sayısı küçük olduğu için yüksek varyanslı olacak — raporda güven aralığıyla dürüstçe verilecek.
- **R4 — Dönemler arası geçen yazarlar:** Etiket yazara mı esere mi verilecek? (S3)
- **R6 — Kaynak kıtlığı (7 Ara tespiti):** Vikikaynak'ta Tanzimat düzyazısı yok denecek kadar az; Servet-i Fünun'dan yalnız Aşk-ı Memnu'nun ilk 3 bölümü var. Ömer Seyfettin (70+ hikâye) ve Ahmet Haşim (deneme) bol. Pilot için ikinci bir kaynak gerekli (bkz. S7).
  *8 Ara güncellemesi:* Gönderilen 6 PDF'ten 4'ü sadeleştirilmiş (İntibah, Mai ve Siyah, Araba Sevdası, Sergüzeşt) → dışarıda. Felâtun Bey (Ötüken) ve Eylül (Can) orijinal dilde ama yalnız tanıtım bölümleri (~2.300 + ~1.500 kelime). Yayınevi baskıları `data/yerel/` altında, git dışında tutuluyor.
- **R5 — Transkripsiyon telifi:** Eski metnin kendisi kamu malı olsa da modern bir yayıncının sadeleştirmesi/işlemesi ayrı hak doğurabilir; bu yüzden lisansı açık kaynak (Vikikaynak vb.) tercih.

## 5. Açık sorular — onaydan önce cevabın gerekli

- **S1 — Başvuru kapsamı:** 4 Ocak'ta tamamlanmış proje raporu mu yükleniyor, yoksa öneri mi? Rapor **deney sonuçlarını** içermek zorundaysa deney modülü öne çekilmeli ve etik/okul izni hemen başlatılmalı. (İnsan katılımcılı çalışmalar için etik kurul / veli izni belgesi istenebilir — güncel çağrı metnini danışmanınla kontrol et.)
- **S2 — Dönem listesi ve yazarlar:** Aşağıdaki aday listeyi danışmanla doğrulamanı istiyorum. Ölüm yılları benim bilgim; **yine de kaynaktan teyit edilecek**. Dönem sütununu bilerek boş bıraktığım yerler belirsiz.

  | Yazar | Ölüm | Önerilen dönem | Not |
  |---|---|---|---|
  | Namık Kemal | 1888 | Tanzimat | |
  | Ahmet Mithat | 1912 | Tanzimat | |
  | Şemsettin Sami | 1904 | Tanzimat | |
  | Recaizade Mahmut Ekrem | 1914 | Tanzimat | Servet-i Fünun'a öncülüğü var — danışman? |
  | Halit Ziya Uşaklıgil | 1945 | Servet-i Fünun | Geç eserleri? |
  | Mehmet Rauf | 1931 | Servet-i Fünun | |
  | Hüseyin Cahit Yalçın | 1957 | Servet-i Fünun | **2028'e kadar telifli → dışarıda** |
  | Ahmet Hikmet Müftüoğlu | 1927 | ? | Servet-i Fünun mu Millî Edebiyat mı? |
  | Şahabettin Süleyman | 1921 | Fecr-i Âti | Düzyazı metni bulunabilir mi? |
  | Ahmet Haşim | 1933 | ? | Fecr-i Âti şairi, düzyazıları Cumhuriyet döneminde |
  | Ömer Seyfettin | 1920 | Millî Edebiyat | |
  | Ziya Gökalp | 1924 | Millî Edebiyat | Düzyazısı edebî değil, düşünce yazısı (tür farkı) |
  | Memduh Şevket Esendal | 1952 | ? | Millî Edebiyat mı erken Cumhuriyet mi? |
  | Sabahattin Ali | 1948 | Erken Cumhuriyet | |
  | Sait Faik Abasıyanık | 1954 | Erken Cumhuriyet | |
  | Reşat Nuri Güntekin | 1956 | ? | **1 Ocak 2027'de** kamu malı olur; dönemi? |

- **S3 — Etiket birimi:** Dönem etiketi yazara mı (yazarın ait olduğu topluluk) yoksa esere mi (yayın yılı + topluluk) verilsin? Benim önerim: **esere**, ama yazar ana dönemi dışında kalan eserler pilotta hariç.
- **S4 — Fecr-i Âti:** Telif ve az yazar nedeniyle ayrı sınıf olarak tutulamayabilir. Seçenekler: (a) yine de sınıf olarak tut, düşük güvenle raporla; (b) ilk sürümde çıkar; (c) Servet-i Fünun ile birleştir. Danışmanın görüşü?
- **S5 — Tür:** Pilotta yalnızca kurmaca düzyazı (roman/hikâye) mı? Makale/deneme karıştırılırsa tür, dönemden daha güçlü sinyal verebilir. Önerim: ilk sürüm **yalnız roman + hikâye**.
- **S7 — İkinci kaynak:** Tanzimat/Servet-i Fünun metinleri nereden gelecek? Seçenekler: (a) senin/danışmanının elindeki aslına sadık baskılardan elle girilen metin (`kaynak=elle`); (b) Kültür Bakanlığı e-kitapları (lisans belirsiz → ham metin repoya konmaz, yalnız özellikler); (c) Internet Archive taramaları (OCR kalitesi düşük olabilir).
- **S6 — Ortam kurulumu:** Python 3.12, Node LTS ve git'i `winget` ile kurmamı onaylıyor musun?
