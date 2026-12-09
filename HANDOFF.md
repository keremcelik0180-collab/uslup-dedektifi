# HANDOFF — oturum devri

> Son güncelleme: **8 Aralık 2026** (son commit `99ac43a`, `origin`'e push edildi; bu dosya dışında commit edilmemiş değişiklik yok).
> Kalıcı kurallar **CLAUDE.md**'de, rota ve kararlar **PLAN.md** (sürüm 2)'de. Bu dosya yalnız "nerede kaldık".
> Kullanıcıyla Türkçe konuş. Kullanıcı lise öğrencisi; danışman öğretmeni var. Başvuru: **4 Ocak 2027**.

## 1. Proje özeti

Telif süresi dolmuş Türkçe edebî düzyazıdan bir pasajın **edebî dönemini** açıklanabilir dil özellikleriyle tahmin
eden model + bunu öğreten çevrimdışı web uygulaması (TÜBİTAK 2204-A). GitHub: `keremcelik0180-collab/uslup-dedektifi` (açık).

| Katman | Teknoloji (doğrulanmış sürümler) |
|---|---|
| Analiz | Python 3.12.10, paket `uslup` (`analysis/`), pandas 3.1, scikit-learn 1.9, numpy 2.5, matplotlib 3.11, pypdf, pymupdf, pytest |
| Web | Vite 8, Svelte 5, TypeScript 6, vitest 5 (`web/`) |
| OCR | Tesseract 5.4 (`C:\Program Files\Tesseract-OCR\tesseract.exe`), dil verisi `C:\Users\kerem\tessdata` (tur, eng, osd; tessdata_best). Ortam değişkenleri `USLUP_TESSERACT`, `USLUP_TESSDATA` ile değiştirilebilir |
| Ortam | Windows 11, PowerShell 5.1 (Git Bash da var). git/npm için PATH'i registry'den yenilemek gerekebilir |

## 2. Mimari (veri akışı)

```
data/works.csv + authors.csv ─► sources prepare ─► (data|data/yerel)/processed/<eser>.txt
   ham: data/raw (açık) · data/yerel/raw/{pdf,docx,tdk} (git dışı)     ▲ fixes.py (data/duzeltmeler.csv)
   pdf: pdftext.py · pdf_ocr: ocr.py (Tesseract, önbellek data/yerel/ocr/) · docx: docxtext.py · vikikaynak: wikitext.py
        │
        ▼ corpus build (copyright.py, metadata.py, segment.py, yinelenen ayıklama)
data/yerel/corpus_tam.csv (tüm pasajlar) · data/corpus.csv (yalnız 'açık' eserler — şu an yalnız başlık satırı)
        │
        ▼ features derlem (text.py + features.py, shared/ sözlükleri)
data/yerel/ozellikler.csv (1569 pasaj × 55 özellik)
        │
        ▼ evaluate (yazar dışarıda, katman başına köken sözlüğü)
reports/degerlendirme*.csv, degerlendirme.md, lr_katsayilar.csv
```

`shared/` Python ve TS'nin ortak tek kaynağı: `spec/` (metin kuralları, özellik tanımları), `features.json` (Türkçe
açıklamalar), `lexicons/` (işlev sözcükleri 38, köken 620 kelime), `fixtures/` (metin, özellik, anlık görüntü).
TS tarafı: `web/src/lib/text.ts`, `features.ts` (+ `features.test.ts` aynı fixture'ları kullanır). Model JSON'u ve TS
tahmini **henüz yok** (`models/` boş). `web/src/App.svelte` yalnız iskelet.

## 3. Önemli dosyalar

| Dosya | İş |
|---|---|
| `PLAN.md` | Sürüm 2: durum, kapsam, Faz A–F, YZ çevrimyazısı protokolü (§4), riskler, açık sorular, karar günlüğü (§7) |
| `KITAP_LISTESI.md` | Dönem bazlı kaynak durumu ve kullanıcıdan istenen kitapların öncelik sırası |
| `data/works.csv` | Eser künyesi: kaynak türü (`vikikaynak/elle/pdf/pdf_ocr/docx`), `kaynak_kimlik` (sayfa `s15-24` ya da paragraf `p3-`), edisyon, lisans, `paylaşım`, `sadeleştirilmiş` |
| `data/authors.csv` | Ölüm yılı + kaynağı, dönem, `dönem_onay`; "Claude seçti" notları |
| `data/duzeltmeler.csv` | Eser bazlı düzeltmeler: `regex` ya da `ocr_bitisik` (birleşik hâli metinde başka yerde geçiyorsa birleştir) |
| `data/koken_adaylar.csv`, `koken_govdeler.csv` | Köken sözlüğü adayları ve hangi eserden geldikleri (katman sözlüğü için şart) |
| `analysis/src/uslup/evaluate.py` | `check_disjoint`, `fold_lexicon`, modeller, bootstrap, rapor |
| `analysis/src/uslup/lexicon.py` | TDK sorgusu (önbellek `data/yerel/raw/tdk/`), `FetchError`'da kelime atlanır |
| `reports/degerlendirme.md` | Son değerlendirme tabloları (otomatik) |

## 4. Mevcut ilerleme

- **Bitti:** ortam; derlem altyapısı (5 kaynak türü, kamu malı kuralı, sadeleştirme filtresi, yinelenen ayıklama);
  55 özellik + yazılı spesifikasyon + Python/TS eşdeğerliği; TDK köken sözlüğü (gövde turu dahil, 0 atlanan);
  değerlendirme ilk sürümü + sızıntı testleri.
- **Derlem (10 eser, 1.778 pasaj; 8 Ara akşamı Mai ve Siyah 2 eklendi):** Tanzimat 3 yazar (Ahmet Mithat, Recaizade — ikisi çok kısa; Nabizade Nazım),
  Servet-i Fünun 2 (Halit Ziya — Mai ve Siyah 1–3. kısım; Mehmet Rauf — Eylül TDK tam metin), Millî Edebiyat 1 (Ahmet Hikmet →
  değerlendirme dışı), Erken Cumhuriyet 3 (hepsi YKY). Çalıkuşu hazır ama 1 Ocak 2027'ye kadar telif nedeniyle dışarıda.
- **9 Ara: Salon Köşelerinde 1. tefrika** (Safvet Ziya, Opus 5.5 çevrimyazısı, 20 pasaj) KULLANICI KARARIYLA derlemde
  (%1,49 > %1). Servet-i Fünun artık 3 yazar. Derlem 12 eser, 2.835 pasaj; köken sözlüğü sürüm 6 / 777 girdi.
  **Sonuç:** LR **0,639** [0,506–0,756], oylama 7/9; noktalamasız 0,612, izafetsiz 0,609, baskıya duyarsız 0,521
  [0,367–0,659], ağaç 0,536, karakter 0,563, şans 0,332. Safvet Ziya doğru (%70); yanlışlar yine Rauf ve Recaizade (→ EC).
  **UYARI — edisyon testi artık sınanabilir** (YKY: 3 yazar, YZ çevrimyazısı: 2 yazar): ham 0,817, dönem artığı 1,000.
  Ancak bu düzende edisyon dönemle tamamen çakışık (YKY = tüm EC, YZ = SF'nin 2/3'ü), dönem artığı fiilen "Halit+Safvet
  Rauf'tan aynı yönde ayrılıyor mu" sorusuna dönüşüyor → yazar ile edisyon ayrılamıyor; 1,000 tasarım kaynaklı da olabilir.
  Somut fark: Eylül TDK'da ayrı 'idi' neredeyse yok (68.728 kelimede 17; bitişik ~2.500), YZ çevrimyazılarında ve
  Araba Sevdası Özgür'de ayrı/bitişik ≈ 1:1. Ya Rauf bitişik yazıyor ya TDK baskısı birleştirmiş — Osmanlıca Eylül
  taramasıyla birkaç sayfa karşılaştırılmalı (açık iş). Rauf'un yanlışlığı baskıya duyarsız modelde de sürüyor (%32).
- **Önceki sonuç** (11 eser, 2.815 pasaj; Araba Sevdası Özgür tam metin; köken sözlüğü sürüm 5 / 727 girdi; yazar başına
  ≤ 60 pasaj, tohum 2027): LR makro-F1 **0,576** [%95 GA 0,449–0,680], noktalamasız LR 0,563, ağaç 0,550, karakter 0,431;
  yazar oylaması LR 6/8. Tanzimat artık tanınıyor (Ahmet Mithat %85, Nabizade %82); yanlışlar Mehmet Rauf (→ Erken
  Cumhuriyet) ve Recaizade (→ Erken Cumhuriyet). **Çoğunluk tabanı 0,000**: yazar dışarıda doğrulamada çoğunluk
  sınıfı hep test yazarının dönemi olmayan sınıfa düşüyor (yapısal); raporda şans düzeyi (1/3) de verilmeli.
  Sıçramanın kaynağı: eğitimde Tanzimat'ın ilk kez ayrı yazılan idi/ile/ise'yi koruyan uzun metni var → sonuç baskının
  bu biçimleri korumasına duyarlı (Can ↔ Özgür: fw_ise etki 1,5, fw_ile 0,73, fw_idi 0,56; tahmin 10/15 aynı).
- **Testler:** pytest 161 geçti (9 Ara); vitest 107 geçti; `npm run build` geçti.

## 5. Bu oturumdaki değişiklikler (8 Ara, son commit'ler)

- `1dd2115` Aşama 2: `text.py`, `features.py`, `lexicon.py`, `ocr.py`, `shared/*`, TS portu; Karabibik, Çağlayanlar,
  Çalıkuşu eklendi; Ahmet Hikmet → Millî Edebiyat.
- `19c1d38` `lexicon.fetch`: bağlantı kopmasında yeniden deneme, 4 başarısızlıkta `FetchError` (önbelleğe yazmaz) + test.
- `0999e6e` Köken sözlüğü tamamlandı (620 girdi), anlık görüntü yenilendi.
- `18c2f3e` `evaluate.py` + `test_evaluate.py`; `docx` kaynak türü (`docxtext.py` + test; `metadata.py`, `paths.py`,
  `sources.py`); Mai ve Siyah 1. kısım derleme girdi.
- `99ac43a` PLAN.md sürüm 2, CLAUDE.md, KITAP_LISTESI.md, README.md yeniden yazıldı; `works.csv`'de Mai ve Siyah
  çevrimyazısının **Claude Opus 5.5** ile yapıldığı kaydedildi (kullanıcı yaptırdı).

## 6. Açık sorunlar / bilinen eksikler

- **YZ çevrimyazısı:** §4 kontrolü bitti. Mai ve Siyah 1 (Opus 5.5) %0,55; Mai ve Siyah 2 (Sonnet 5.5) %1,7 →
  kullanıcı %1 kuralını bu eser için kaldırdı, derlemde (raporda sınırlılık; duyarlılık analizinde ikisi de çıkarılır).
  `docxtext` `[?]`/`[okunamadı]` işaretlerini siler. `works.csv`'de genel `dışla` sütunu var (şu an boş). Tarama:
  `C:\Users\kerem\Downloads\Mai ve Siyah.pdf` (PDF sayfası n = kitap sayfaları 2n-2 / 2n-1; ör. PDF s.10 = kitap 18–19).
  Render için pymupdf (`pdftoppm` yok; Read aracı PDF açamıyor).
- Köken sözlüğü sürüm 2 (8 Ara): adaylar 10 eserlik derlemden yeniden üretildi (1.468 aday → 782 girdi). Dondurmadan
  önce yeni eser gelirse yine `lexicon adaylar → getir → kur → features anlik`.
- **Edisyon tahmini artık sınanamıyor:** Eylül Can parçası dışlanınca Can tek yazara indi; rapor "sınanabilir grup
  yok" diyor. Önceki sonuç (bf67b5a):  (`edition.py`, raporda ayrı bölüm): dönem artığıyla Can duyarlılığı 0,17, yazar
  oylaması 3/5 = çoğunluk tabanı → YKY/Can için uyarı yok. Zayıf test (2 Can yazarı, 24 pasaj); YZ çevrimyazısı,
  Anadolu Üniv., Ötüken tek yazarlı → sınanamıyor.
- **Eylül iki baskı karşılaştırması yapıldı** (raporda bölüm, `reports/edisyon_cift_*.csv`): Can ~%6,5 kelime farklı,
  bir kısmı sadeleştirme ("pederine"→"babasına"). Noktalama baskıya en duyarlı özellik. Tahmin 8/9 pasajda aynı.
  Araba Sevdası artık **Özgür** baskısından tam metin; Can parçası çıkarıldı (Can ↔ Özgür ~%8,7 farklı, ek-fiil birleştirme).
  Derlemde Can baskısı kalmadı; iki çift de raporda (`EDITION_PAIRS`).
- **Yazım ablation'ları yapıldı** (9 Ara): izafetsiz 0,570, noktalamasız 0,563, baskıya duyarlı her şey çıkarılınca
  0,497 [0,344–0,636]; şans 0,331. `lr_baskiya_duyarsiz` sonradan eklendi (Can ↔ Özgür bulgusu).
- **Faz B eksikleri:** grafikler, duyarlılık analizleri
  (YZ çevrimyazısı çıkarılınca; Ahmet Hikmet Servet-i Fünun sayılınca; tavan 30/60/sınırsız), "eski/yeni" iki sınıflı
  analiz, tahmin başına en etkili 3 özellik açıklaması.
- **Edisyon karışması riski:** Erken Cumhuriyet'in tamamı YKY; Servet-i Fünun'un ana metni YZ çevrimyazısı (şapkalı,
  tireli izafet). Noktalama: Otlakçı diyalog çizgisi 4,24/100 kelime, diğerlerinde 0.
- `data/corpus.csv` boş: açık (Vikikaynak) eserlerin hepsi "sadeleştirilmiş mi bilinmiyor" diye dışarıda.
- Çağlayanlar OCR'ında 17 bölünmüş kelime kalıntısı (önemsiz, düzeltilmedi).
- Windows Smart App Control bir kez sklearn DLL'ini engelledi, sonra kendiliğinden izin verdi. Tekrarlarsa
  güvenlik ayarını **değiştirme**, kullanıcıya söyle.
- Arka planda çalışan uzun komutlar uygulama yeniden başlayınca ölebilir (TDK sorgusu bir kez böyle durdu).
- Açık sorular (PLAN §6): başvuru biçimi (rapor mu öneri mi), "Claude seçti" etiketlerinin danışman onayı.

## 7. Teknik kararlar (gerekçeleri PLAN.md §7'de)

- Değerlendirme yazar dışarıda; yalnız ≥ 2 yazarlı dönemler; makro-F1 birleştirilmiş tahminlerden (katman başına
  tek sınıf), GA yazar küme bootstrap'ı; yazar başına pasaj tavanı + `class_weight="balanced"`; iç döngü `GroupKFold(3)`.
- Köken sözlüğü TDK "lisan" alanından, dönem etiketine bakmadan seçilen adaylardan; her katmanda yalnız eğitim
  eserlerinin adaylarıyla (`fold_lexicon`).
- Oranlar 100 kelime başına; şapkalar sayımdan önce silinir; işlev sözcükleri köken sayımına girmez; `-dı/-mış` yok.
- Derlem **20 Aralık'ta dondurulur**; sonra gelen metinler (Çalıkuşu dahil) dış test / Dedektif pasajı.
- Osmanlıca → Latin: yalnız PLAN §4 protokolüyle YZ çevrimyazısı; Claude kendi okuyamadığı metni tahminle çevirmez.

## 8. Çalışma kuralları (CLAUDE.md'ye ek pratik notlar)

- Python'u her zaman `-I -X utf8` ile çalıştır (cp1254 konsol; ham veri güvenilmez). Commit mesajı dosyadan/heredoc'tan.
- Commit sonuna `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` ekleniyor. `data/yerel/` asla commit edilmez.
- Kullanıcı yeni PDF/docx'i `@C:\Users\kerem\Downloads\...` ile verir: önce editör notu/sadeleştirme kontrolü,
  sonra `data/yerel/raw/<tür>/<eser_id>.<uzantı>`'a kopyala, `works.csv` satırı ekle, `sources prepare --eser ID`,
  çıktıyı gözle kontrol et, `corpus build`, `features derlem`, gerekirse `evaluate`.
- Özellik ya da sözlük değişince: `features anlik` → `pytest` + `npm test`.

## 9. Çalıştırma, test, derleme

`analysis/` içinde (PowerShell):
```powershell
.\.venv\Scripts\python -I -X utf8 -m pytest -q
.\.venv\Scripts\python -I -X utf8 -m uslup.sources prepare      # OCR'lı eserler ilk seferde dakikalar sürer
.\.venv\Scripts\python -I -X utf8 -m uslup.corpus build
.\.venv\Scripts\python -I -X utf8 -m uslup.features derlem
.\.venv\Scripts\python -I -X utf8 -m uslup.evaluate             # ~1 dk
```
`web/` içinde: `npm test` · `npm run build`.

## 10. Sıradaki adımlar (öncelik sırası)

1. **Kullanıcıya sor / onayla:** son mesajda "Faz B ile devam edeyim mi?" soruldu, cevap gelmedi. Kullanıcı
   kitap gönderirse önce onları işle (Faz A önceliklidir; dondurma 20 Ara).
2. (bitti) Mai ve Siyah kontrolü ve köken sözlüğü sürüm 2.
3. (bitti) Mai ve Siyah 3. kısım (%1,7, kullanıcı kararıyla derlemde; s. 417–418 alınmadı).
4. Faz B (PLAN.md): (edisyon tahmini, iki baskı, yazım ablation'ı bitti) → duyarlılık analizleri → eski/yeni iki sınıflı analiz →
   grafikler (grafik kodundan önce `dataviz` becerisini oku) → tahmin açıklaması. Hepsi `evaluate` tek komutuyla.
5. 20 Ara: derlem dondurma (`git tag derlem-v1`), ardından Faz C (model JSON + TS tahmini), D (web), E (rapor).
