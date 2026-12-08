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
- **Derlem (9 eser, 1.569 pasaj):** Tanzimat 3 yazar (Ahmet Mithat, Recaizade — ikisi çok kısa; Nabizade Nazım),
  Servet-i Fünun 2 (Halit Ziya — Mai ve Siyah 1. kısım; Mehmet Rauf — 9 pasaj), Millî Edebiyat 1 (Ahmet Hikmet →
  değerlendirme dışı), Erken Cumhuriyet 3 (hepsi YKY). Çalıkuşu hazır ama 1 Ocak 2027'ye kadar telif nedeniyle dışarıda.
- **İlk sonuç** (yazar başına ≤ 60 pasaj, tohum 2027, tekrarlanabilir doğrulandı): LR makro-F1 0,397
  [%95 GA 0,312–0,421], çoğunluk tabanı 0,232, noktalamasız LR 0,400, ağaç 0,365, karakter n-gram 0,336.
  Erken Cumhuriyet %82–87 doğru; Tanzimat/Servet-i Fünun ayrılamıyor (veri yetersiz).
- **Testler:** pytest 146 geçti; vitest 107 geçti; `npm run build` geçti.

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

- **YZ çevrimyazısı protokolü eksik:** Mai ve Siyah 1. kısımda 3 sayfa kontrol edildi (s. 1, 18, 79 → 1 hata:
  s. 18 "yanlış" yerine "yakışmış"); protokol ≥ 5 ister → **2 rastgele sayfa daha**. Tarama:
  `C:\Users\kerem\Downloads\Mai ve Siyah.pdf` (PDF sayfası n = kitap sayfaları 2n-2 / 2n-1; ör. PDF s.10 = kitap 18–19).
  Render için pymupdf (`pdftoppm` yok; Read aracı PDF açamıyor).
- **Köken sözlüğü adayları eski:** `koken_adaylar.csv` Karabibik, Çağlayanlar, Çalıkuşu, Mai ve Siyah eklenmeden
  üretildi; bu eserler aday katkısı yapmıyor. Yenilemek = sözlük sürüm değişikliği (sonuçlara bakarak değil,
  dondurmadan önce karar verilmeli; TDK sorgusu saatler sürebilir).
- **Faz B eksikleri:** grafikler, edisyon tahmini deneyi, yazım (izafet/şapka) ablation'ı, duyarlılık analizleri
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
2. Mai ve Siyah çevrimyazısı: 2 rastgele sayfa daha taramayla karşılaştır, sonucu `works.csv` `not`'una ve
   `KITAP_LISTESI.md` §4'e yaz.
3. Köken sözlüğü adaylarının yeni eserlerle yenilenip yenilenmeyeceğine karar ver (kullanıcıya sor; dondurmadan önce).
4. Faz B (PLAN.md): edisyon tahmini deneyi → yazım ablation'ı → duyarlılık analizleri → eski/yeni iki sınıflı analiz →
   grafikler (grafik kodundan önce `dataviz` becerisini oku) → tahmin açıklaması. Hepsi `evaluate` tek komutuyla.
5. 20 Ara: derlem dondurma (`git tag derlem-v1`), ardından Faz C (model JSON + TS tahmini), D (web), E (rapor).
