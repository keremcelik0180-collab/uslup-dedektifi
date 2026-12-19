# HANDOFF — oturum devri

> Son güncelleme: **19 Aralık 2026 akşamı**. Bu dosyayla birlikte commit edilip `origin`'e push edildi; çalışma ağacı temiz.
> Kalıcı kurallar **CLAUDE.md**'de; rota, kararlar ve sonuçlar **PLAN.md**'de (§3 başında **gün gün yol haritası**,
> §4 YZ protokolü, §7 karar günlüğü). Bu dosya yalnız "nerede kaldık ve sıradaki iş".
> Kullanıcıyla **Türkçe** konuş; kullanıcı lise öğrencisi, danışman öğretmeni var. Hızlı ilerlemek istiyor.
> Başvuru **4 Ocak 2027**, sistem **17.30**'da kapanır. Derlem **19 Ara'da donduruldu** (`git tag derlem-v1`).

## 1. Proje özeti

Telif süresi dolmuş Türkçe edebî düzyazıdan bir pasajın **edebî dönemini** (Tanzimat / Servet-i Fünun / Erken
Cumhuriyet) açıklanabilir dil özellikleriyle tahmin eden model + bunu öğreten **çevrimdışı** web uygulaması
(TÜBİTAK 2204-A, Türk Dili ve Edebiyatı). GitHub: `keremcelik0180-collab/uslup-dedektifi` (açık depo; `data/yerel/` git dışı).

| Katman | Teknoloji |
|---|---|
| Analiz | Python 3.12, paket `uslup` (`analysis/`, venv `analysis/.venv`), pandas, scikit-learn, matplotlib, pymupdf, pytest |
| Web | Vite 8 + Svelte 5 + TypeScript 6, vitest (`web/`) |
| OCR | Tesseract 5.4 (`C:\Program Files\Tesseract-OCR\tesseract.exe`), tessdata `C:\Users\kerem\tessdata` |
| Ortam | Windows 11; PowerShell 5.1 + Git Bash. Konsol cp1254 → Python her zaman `-I -X utf8` |

## 2. Durum (19 Ara)

| Faz (PLAN §3) | Durum |
|---|---|
| A — Derlem | ✅ Donduruldu: 22 metin dosyası, 14 eser, **2.755 pasaj, 11 yazar** (`reports/derlem_ozeti.csv`) |
| B — Değerlendirme | ✅ Ana sonuç, ablation'lar, edisyon testleri, eski/yeni, duyarlılık, tahmin gerekçeleri, 4 şekil |
| C — Model JSON + TS tahmini | ✅ `models/donem_lr_v1.json`, `web/src/lib/model.ts`; 200 pasajda Python = TS |
| D — Web | 🟡 D-1 Laboratuvar ✅ (19 Ara: `lib/Laboratuvar.svelte`, `lib/lab.ts`, TS `normalizeText` + `shared/fixtures/normalize.json`; tarayıcıda denendi; uzun metin pasajlara bölünüp olasılıklar ortalanır, dönem cetveli tasarımı). Keşif: `reports/kesif.md` (SONRADAN EKLENDİ). D-2 Dedektif ✅ (`lib/Dedektif.svelte`, `models/dedektif_v1.json` ← `python -m uslup.dedektif`; PLAN §7). **Sıradaki: 28 Ara ağsız build testi, ekran görüntüleri, rapor Bulgular** |
| E — Başvuru raporu | 🟡 `reports/basvuru/rapor_taslak.md`: özet, yöntem, Tablo 1–2 hazır; bulgular ve öğrenci bölümleri yok |

Yol haritasında Faz C'nin tarihi 22–23 Ara idi; **3 gün öndeyiz**. Laboratuvar 24–25, Dedektif 26–27 Ara planlı.

**Derlem:**

| Dönem | Yazarlar (değerlendirmede pasaj) |
|---|---|
| Tanzimat | Ahmet Mithat 13 · Recaizade 60 · Nabizade Nazım 60 · Samipaşazade Sezai 45 (YZ) |
| Servet-i Fünun | Halit Ziya 60 (YZ) · Mehmet Rauf 60 (TDK) · Safvet Ziya 60 (YZ) · Tevfik Fikret 27 (YZ) |
| Erken Cumhuriyet | Esendal 60 · Sabahattin Ali 60 · Sait Faik 60 (hepsi YKY) |

YZ = Osmanlıca taramadan Claude Opus/Sonnet çevrimyazısı (PLAN §4). Millî Edebiyat ana modelden çıkarıldı (S3).
Çalıkuşu hazır ama **1 Ocak 2027**'ye kadar telifli → o gün dış test (rapora ek).

**Sonuçlar** (`reports/degerlendirme.md`; yazar dışarıda, yazar başına ≤ 60 pasaj, tohum 2027, 565 pasaj):

| Analiz | makro-F1 [%95 GA] | yazar oylaması |
|---|---|---|
| `lr` (ana model, önceden sabit) | **0,606** [0,516–0,678], şans 0,333 | 9/11 |
| `lr_noktalamasiz` · `lr_izafetsiz` · `lr_baskiya_duyarsiz` (sonradan) | 0,505 · 0,581 · 0,442 | 7 · 9 · 6 /11 |
| `agac` · `karakter` | 0,775 · 0,606 | 11 · 8 /11 |
| Eski/yeni iki sınıf | 0,729 [0,624–0,826], şans 0,483 | 9/11 |
| Tavan 30 · tavan yok | 0,620 · 0,559 | 10 · 9 /11 |
| YZ çevrimyazısız | 0,782 — **karşılaştırılamaz**: Servet-i Fünun'da yalnız Rauf kalıyor, iki sınıf | 6/6 |

LR'de yanlış yazarlar: Ahmet Mithat (→ EC) ve Sezai (→ SF; geçiş yazarı). Karar ağacının 0,55 → 0,78 sıçraması
sonuca bakıp model değiştirme gerekçesi **değil** (kullanıcıya bu yüzden ana model LR diye söylendi).

## 3. Açık uyarılar (raporda sınırlılık)

1. **Edisyon karışması:** edisyon tahmini (YKY ↔ YZ çevrimyazısı) dönem artığında **0,631** (önceki 1,000). YZ artık iki
   dönemde (Sezai Tanzimat) ama EC'nin tamamı YKY → uyarı sürüyor.
2. **YZ çevrimyazısı hata oranları** (PLAN §4): Mai ve Siyah 1 %0,55 · 2 ve 3 %1,7 · Salon 1. tefrika %1,49 (bu üçü
   **kullanıcı kararıyla** %1 kuralına rağmen derlemde) · Fikret %0,89 · Sezai %0,80 · Salon 2.–3. %0,45.
   Karşılaştırmaları da YZ yaptı; Osmanlıca bilen bir kişinin birkaç sayfaya bakması raporda isteniyor (kullanıcıda).
3. YZ'siz duyarlılık Servet-i Fünun için yapılamıyor (yukarıda).
4. Can baskıları dili güncelliyor (Eylül ~%6,5, Araba Sevdası ~%8,7) → derlemde Can yok; bulgu raporlanır.
5. Danışmana sorulacaklar (S2): "Claude seçti" dönem etiketleri (`data/authors.csv` `not` sütunu; Fikret, Sezai,
   Safvet Ziya, Nabizade, Esendal…), Tarlada / Meftur-ı Gayret'teki **"Es'ad Necîb"** imzasının Fikret'e ait olduğu,
   YZ çevrimyazısı yöntemi.
6. Tasarım notu (değiştirilmedi): pasajda paragraflar tek `\n` ile birleşiyor, cümle bölme `\n\n`'e bakıyor → noktasız
   biten diyalog satırı sonraki paragrafla tek cümle sayılabilir. Değiştirmek sonuçları ve TS'yi değiştirir; dondurmadan
   sonra yapılmamalı, sınırlılık olarak yazılabilir.

## 4. Dosya yerleri

| Yer | İçerik |
|---|---|
| `PLAN.md` | §1 durum ve sonuçlar, §3 yol haritası + fazlar, §4 YZ protokolü, §5 riskler, §6 açık sorular, §7 günlük |
| `KITAP_LISTESI.md` | Kaynak durumu; Opus'a çevrilecekler (Ahmet Hikmet, Faik Âli, Ali Ekrem… → Faz F, dondurma geçti) |
| `reports/basvuru/rapor_taslak.md` | Başvuru raporu taslağı: `[ÖĞRENCİ]` bölümleri kullanıcının, `[DONDURMA]` sayılar Claude'un |
| `reports/degerlendirme.md` | Bütün sayıların tek kaynağı (otomatik); `degerlendirme_*.csv`, `duyarlilik.csv`, `edisyon_*.csv` |
| `reports/sekiller/` | `sekil1_karisiklik`, `sekil2_yazar_dogrulugu`, `sekil3_katsayilar`, `sekil4_dagilim` (.png) |
| `data/works.csv` · `authors.csv` · `duzeltmeler.csv` | Künye · yazar/dönem · ham dosyaya dokunmadan düzeltmeler |
| `data/yerel/` (git dışı) | `raw/` ham kaynaklar (`elle/` YZ çevrimyazıları, `tdk/` sözlük önbelleği), `processed/`, `corpus_tam.csv`, `ozellikler.csv`, `opus_paketi/` |
| `shared/` | `spec/`, `features.json` (özellik adları, açıklamalar, edebî karşılık), `lexicons/` (işlev, köken **sürüm 7**, 1.042 girdi), `fixtures/` |
| `analysis/src/uslup/` | `sources`, `pdftext`, `docxtext` (`plain_to_text`: `elle` dergi metinleri), `ocr`, `fixes`, `corpus`, `segment`, `copyright`, `metadata`, `text`, `features`, `lexicon`, `evaluate`, `edition`, `edition_pair`, **`sensitivity`**, **`figures`**, **`export`** |
| `models/donem_lr_v1.json` | Son LR (C=0,01; 565 pasaj; tam köken sözlüğü): ortalama, ölçek, katsayılar, sabit, sınıflar |
| `web/src/lib/` | `text.ts`, `features.ts` (Python'la eşdeğer), `model.ts` (`predict(features)` → `{period, probabilities, reasons}`) |

## 5. Komutlar (`analysis/` içinde, PowerShell; `$py = ".\.venv\Scripts\python -I -X utf8"`)

```powershell
.\.venv\Scripts\python -I -X utf8 -m pytest -q          # 169 test
.\.venv\Scripts\python -I -X utf8 -m uslup.corpus build
.\.venv\Scripts\python -I -X utf8 -m uslup.features derlem   # özellik/sözlük değişince önce: features anlik
.\.venv\Scripts\python -I -X utf8 -m uslup.evaluate     # ~40 sn → reports/degerlendirme.md + sekiller/
.\.venv\Scripts\python -I -X utf8 -m uslup.export       # → models/donem_lr_v1.json + shared/fixtures/model_tahmin.json
```
`web/` içinde: `npm test` (334) · `npm run build` (svelte-check + vite) · `npm run dev`.

## 6. Çalışma notları ve tuzaklar

- Python'u `-I -X utf8` ile çalıştır; ham indirmeler güvenilmez veri. Dosyaları LF + UTF-8 yaz. Bash heredoc'ta
  iç içe heredoc kullanma (bir kez bozuldu); uzun betikleri scratchpad'e yazıp çalıştırmak güvenli.
- Commit mesajı dosyadan (`git commit -F`), sonu `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
  Commit/push yalnız kullanıcı isteyince (bu oturumda her faz sonunda istedi). `data/yerel/` asla commit edilmez.
- `sensitivity`, `figures`, `edition`, `export` modülleri `evaluate`'ten içe aktarır; `evaluate` onları yalnız `main()`
  içinde içe aktarır (döngüsel içe aktarmayı önlemek için) — bu düzeni bozma.
- `evaluate` GridSearchCV'yi `n_jobs=-1` ile çalıştırır (sonuç deterministik; 17 Ara'da çıktıların bayt bayt aynı
  kaldığı doğrulandı). Optimizasyon yapılırsa önce `reports/` ve `ozellikler.csv`'nin kopyasını al, sonra karşılaştır.
- Köken sözlüğü değişince `lexicon.py`'deki `"sürüm"` **elle** +1 ve yorumuna not (17 Ara'da unutulmuştu, 19 Ara'da 7 yapıldı).
- TDK `lexicon getir` çok uzun sürebilir (17 Ara: 3 sa 19 dk). Doğrudan arama turu bitince ikinci "gövde tahmini turu"
  kullanıcı isterse kesilebilir; `kur` önbellekteki verilerle çalışır.
- Sonradan eklenen analizler kodda ve PLAN'da "SONRADAN EKLENDİ" diye işaretlenir.
- Python ↔ TS: her özellik/model değişikliğinde `features anlik` ve `export` yeniden çalıştırılır; `pytest` + `npm test`
  aynı fixture'larda yeşil olmalı (1e-9).

## 7. Sıradaki adımlar (PLAN §3 yol haritası)

1. ✅ **Faz D-1 — Laboratuvar** (`web/src/`; derlem dağılım grafiği yok — kesme listesinde): metin kutusu → `extract(text)` (köken sözlüğü `shared/lexicons/koken.json`)
   → `predict()` → üç dönemin olasılığı + en etkili 3 özelliğin Türkçe gerekçesi (`shared/features.json`'daki `ad`,
   `ne_olcer`, `edebi_karsilik`; işlev sözcükleri için `"“{kelime}” sıklığı"` şablonu). Çok kısa metinde (< 60 kelime)
   uyarı. Ağ isteği yok; kişisel veri alanı yok. Bileşenler `web/src/lib/` yanında küçük Svelte dosyaları olsun.
2. **Faz D-2 — Dedektif:** pasaj → öğrenci dönem seçer → doğru cevap + model tahmini + 3 ipucu.
   **Önce çözülmesi gereken soru (kullanıcıya sor):** hangi pasajlar? Kural: model o pasajı/yazarı eğitimde görmemiş
   olmalı (CLAUDE.md). Yayınevi metinleri (`paylaşım=yerel`) web paketine **konamaz** (depo açık). Seçenekler:
   (a) `data/processed/` altındaki açık lisanslı Vikikaynak metinleri (Aşk-ı Memnu, Ömer Seyfettin'in 3 hikâyesi) —
   ama derlemden "sadeleştirilmiş baskı olabilir (bilinmiyor)" diye dışlandılar; Halit Ziya eğitimde olduğundan
   "görülmemiş eser" ama "görülmüş yazar", Ömer Seyfettin Millî Edebiyat (sınıfı yok) — dürüstçe etiketle; (b) 1 Ocak'tan sonra Çalıkuşu
   (Millî Edebiyat → modelde sınıfı yok); (c) kamu malı metinlerden yerel olmayan başka kaynaklar.
   Tahmin, pasajın yazarını görmemiş katman modelinden olmalı (ana modelden değil) ya da açıkça belirtilmeli.
3. 28 Ara: `npm run build` çıktısının ağ kapalıyken çalıştığını doğrula, ekran görüntüleri al.
4. **Rapor:** Bulgular bölümü (Tablo 4: modeller, Tablo 5: ablation/duyarlılık, Tablo 6: iki baskı; Şekil 1–4) —
   sayılar yalnız `degerlendirme.md`'den. Özetteki sayılar 17 Ara sonuçlarıyla güncel. Sınırlılıklara §3'teki maddeler.
5. 1 Oca: Çalıkuşu dış testi (`corpus build --tarih 2027-01-01`), rapora ek. 2 Oca: PDF (2–20 sayfa, özet 150–250 kelime).

**Kullanıcının elindeki işler:** danışman görüşmesi (§3.5), raporun `[ÖĞRENCİ]` bölümleri (amaç, giriş, iş-zaman,
kaynakça, sonuç-tartışma, öneriler), isteğe bağlı ≤ 3 dk video, 4 Ocak öğleden önce yükleme.

**Yeni oturum için:** "HANDOFF.md'yi oku, Faz D Laboratuvar ile devam et" demek yeterli.
