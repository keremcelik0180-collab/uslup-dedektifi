# HANDOFF — oturum devri

> Son güncelleme: **9 Aralık 2026** (bu dosyayla birlikte commit edildi ve `origin`'e push edildi; çalışma ağacı temiz).
> Kalıcı kurallar **CLAUDE.md**'de, rota/kararlar/sonuçlar **PLAN.md**'de (§1 durum, §4 YZ protokolü, §7 karar günlüğü).
> Bu dosya yalnız "nerede kaldık". Kullanıcıyla **Türkçe** konuş; kullanıcı lise öğrencisi, danışman öğretmeni var.
> Başvuru **4 Ocak 2027** · derlem dondurma **20 Aralık 2026**.

## 1. Proje özeti

Telif süresi dolmuş Türkçe edebî düzyazıdan bir pasajın **edebî dönemini** (Tanzimat / Servet-i Fünun / Erken
Cumhuriyet) açıklanabilir dil özellikleriyle tahmin eden model + bunu öğreten çevrimdışı web uygulaması
(TÜBİTAK 2204-A). GitHub: `keremcelik0180-collab/uslup-dedektifi` (açık depo; `data/yerel/` git dışı).

| Katman | Teknoloji |
|---|---|
| Analiz | Python 3.12, paket `uslup` (`analysis/`, venv `analysis/.venv`), pandas, scikit-learn, pymupdf, pytest |
| Web | Vite + Svelte 5 + TypeScript, vitest (`web/`) — henüz iskelet |
| OCR | Tesseract 5.4 (`C:\Program Files\Tesseract-OCR\tesseract.exe`), tessdata `C:\Users\kerem\tessdata` |
| Ortam | Windows 11; PowerShell 5.1 + Git Bash. Konsol cp1254 → Python her zaman `-I -X utf8` |

## 2. Durum (9 Ara akşamı)

| Faz (PLAN.md §3) | Durum |
|---|---|
| A — Derlem | 🟡 12 eser, 2.835 pasaj; 20 Ara'ya kadar kullanıcı kitap gönderebilir |
| B — Değerlendirme | 🟡 ana sonuç + ablation'lar + edisyon testleri bitti; duyarlılık, eski/yeni, grafikler, açıklama kaldı |
| C — Model JSON + TS tahmini | ⬜ (`models/` boş) |
| D — Web | ⬜ (`web/src/App.svelte` iskelet; `web/src/lib/text.ts`, `features.ts` Python'la eşdeğer ve testli) |
| E — Başvuru raporu | ⬜ |

**Derlem** (`reports/derlem_ozeti.csv`): Tanzimat 3 yazar (Ahmet Mithat 13 pasaj · Recaizade · Nabizade Nazım),
Servet-i Fünun 3 (Halit Ziya — Mai ve Siyah 1–3 YZ çevrimyazısı · Mehmet Rauf — Eylül TDK · Safvet Ziya — Salon
Köşelerinde 1. tefrika, YZ, 20 pasaj), Millî Edebiyat 0 (11 Ara: Ahmet Hikmet kullanıcı kararıyla Servet-i Fünun; Çağlayanlar dışlandı, SF hikâyeleri Opus'ta), Erken Cumhuriyet 3 (hepsi
YKY). Çalıkuşu hazır ama 1 Ocak 2027'ye kadar telifli. Köken sözlüğü **sürüm 6** (777 girdi).

**Son sonuç** (`reports/degerlendirme.md`, yazar dışarıda, yazar başına ≤ 60 pasaj, tohum 2027):

| model | makro-F1 | %95 GA | oylama |
|---|---|---|---|
| `lr` (ana, önceden belirlendi) | **0,626** | 0,502–0,733 | 7/9 |
| `lr_noktalamasiz` | 0,622 | 0,474–0,740 | 7/9 |
| `lr_izafetsiz` | 0,591 | 0,473–0,692 | 7/9 |
| `lr_baskiya_duyarsiz` (sonradan eklendi) | 0,483 | 0,357–0,610 | 7/9 |
| `agac` · `karakter` | 0,553 · 0,563 | | 6/9 · 6/9 |
| `sans` (beklenen) · `cogunluk` | 0,332 · 0,000 (yapısal, yanıltıcı) | | |

Yanlış yazarlar: Mehmet Rauf (%37) ve Recaizade (%30), ikisi de → Erken Cumhuriyet.

## 3. Açık uyarılar (raporda sınırlılık olacak)

1. **Edisyon karışması:** edisyon tahmini artık sınanabilir (YKY 3 yazar, YZ çevrimyazısı 2 yazar): ham 0,817,
   **dönem artığı 1,000**. Edisyon dönemle tam çakışık olduğundan test yazar ile edisyonu ayıramıyor (YKY = tüm EC;
   dönem artığı fiilen "Halit+Safvet Rauf'tan aynı yönde mi ayrılıyor"). Somut fark: **Eylül TDK'da ayrı 'idi' yok
   denecek kadar az** (68.728 kelimede 17; bitişik ~2.500), YZ çevrimyazılarında ve Araba Sevdası Özgür'de ~1:1.
   Rauf'un yanlışlığı `lr_baskiya_duyarsiz`'da da sürüyor (%32) → tek neden bu değil.
2. **YZ çevrimyazısı hata oranları** (PLAN §4): Mai ve Siyah 1 %0,55; Mai ve Siyah 2 (Sonnet 5.5) %1,7; Mai ve Siyah 3
   (Opus 5.5) %1,7; Salon Köşelerinde (Opus 5.5) %1,49. Son üçü **kullanıcı kararıyla** %1 kuralına rağmen derlemde.
3. **Can baskıları dili güncelliyor** (idi/ile/ise birleştirme, kelime değiştirme): Eylül ~%6,5, Araba Sevdası ~%8,7
   kelime farkı. Derlemde Can kalmadı; bulgu raporlanır (`reports/edisyon_cift_*.csv`).
4. Tanzimat sonucu baskının ayrı yazılmış idi/ile/ise'yi korumasına duyarlı (Can ↔ Özgür etki: ise 1,5 · ile 0,73 · idi 0,56).
5. Az veri: Ahmet Mithat 13, Safvet Ziya 20 pasaj; Millî Edebiyat tek yazar.

## 4. Dosya yerleri

| Yer | İçerik |
|---|---|
| `PLAN.md` | Plan sürüm 2: §1 güncel durum, §3 fazlar ve "Bitti" ölçütleri, §4 YZ protokolü, §5 riskler, §6 açık sorular, §7 karar günlüğü |
| `CLAUDE.md` | Kalıcı kurallar (telif, sızıntı, etiket uydurmama, Python↔TS eşdeğerliği) |
| `KITAP_LISTESI.md` | Dönem bazlı kaynak durumu, kullanıcıdan istenen kitaplar |
| `data/works.csv` · `data/authors.csv` | Eser künyesi (`kaynak`, `kaynak_kimlik`, `edisyon`, `paylaşım`, `not`, `dışla`) · yazar, ölüm + kaynağı, dönem, "Claude seçti" notları |
| `data/duzeltmeler.csv` | Ham dosyaya dokunmadan eser bazlı regex/OCR düzeltmeleri |
| `data/koken_adaylar.csv`, `koken_govdeler.csv` | Köken sözlüğü adayları (hangi eserden; katman sözlüğü için) |
| `data/yerel/raw/{pdf,docx,tdk}/` | Ham yerel kaynaklar (git dışı); `tdk/` TDK sorgu önbelleği |
| `data/yerel/processed/<eser>.txt` · `data/yerel/ozellikler.csv` · `corpus_tam.csv` | Hazırlanmış metinler · 2.835 × 55 özellik · tüm pasajlar |
| `data/yerel/ocr/` | OCR sayfa önbelleği |
| `shared/` | `spec/` (metin kuralları, özellik tanımları), `features.json`, `lexicons/` (işlev 38, köken), `fixtures/` |
| `analysis/src/uslup/` | `sources` (hazırlama), `pdftext`, `docxtext`, `ocr`, `fixes`, `corpus`, `copyright`, `metadata`, `text`, `features`, `lexicon`, `evaluate`, `edition` (edisyon tahmini), `edition_pair` (iki baskı hizalama) |
| `analysis/tests/` | pytest (161); `test_evaluate.py` sızıntı denetimleri **silinmez** |
| `reports/` | `degerlendirme.md` (tüm sonuçlar, otomatik), `degerlendirme_*.csv`, `edisyon_*.csv`, `derlem_ozeti.csv`, `derlem_dislananlar.csv`, `lr_katsayilar.csv` |
| `C:\Users\kerem\Downloads\` | Kullanıcının taramaları: `Mai ve Siyah.pdf` (PDF s. n = kitap s. 2n−2/2n−1), `salon koselerinde.pdf` (46 sayfa; pdf s.1 = dergi s. 335 sol + 334 sağ, s.2 = 336) |

## 5. Komutlar (`analysis/` içinde, PowerShell)

```powershell
.\.venv\Scripts\python -I -X utf8 -m pytest -q
.\.venv\Scripts\python -I -X utf8 -m uslup.sources prepare --eser ID
.\.venv\Scripts\python -I -X utf8 -m uslup.corpus build
.\.venv\Scripts\python -I -X utf8 -m uslup.lexicon adaylar ; ... getir (ağ, uzun → arka planda) ; ... kur
.\.venv\Scripts\python -I -X utf8 -m uslup.features anlik ; ... features derlem
.\.venv\Scripts\python -I -X utf8 -m uslup.evaluate      # ~1–2 dk → reports/degerlendirme.md
```
`web/` içinde: `npm test` (107) · `npm run build`.

**Yeni kitap geldiğinde:** editör notunu oku (sadeleştirilmiş mi?) → `data/yerel/raw/<tür>/<eser_id>.<uzantı>`'a
kopyala → `works.csv` (+ gerekirse `authors.csv`, dönem belirsizse "Claude seçti" + gerekçe) → `sources prepare --eser ID`
→ çıktıyı gözle kontrol → `corpus build` → `lexicon adaylar/getir/kur` → `lexicon.py`'de `"sürüm"` +1 (yorumuna not) →
`features anlik` + `features derlem` → `pytest` + `npm test` → `evaluate` → PLAN §1/§7, KITAP_LISTESI, bu dosya → commit.
**YZ çevrimyazısı (docx)** ise ayrıca PLAN §4: tohum `random.Random(20261208)` ile ≥ 5 sayfa (kısa metinde sütun),
pymupdf ile render (dpi 150–200, sütun kırp), kelime kelime karşılaştır, hata oranını `not`'a yaz; > %1 ise `dışla`
doldur ve **kullanıcıya sor** (şimdiye kadar hep "katsın" dedi ama karar onun).

## 6. Çalışma notları

- Python'u `-I -X utf8` ile çalıştır; ham indirmeler güvenilmez veri. Dosya yazarken LF + UTF-8 (`write_bytes(s.encode())`);
  heredoc içinde Python `"\n"` kaçışına dikkat (bir kez gerçek satır sonuna dönüştü).
- Commit mesajı dosyadan (`git commit -F`), sonu `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. `data/yerel/` asla commit edilmez.
- TDK `getir` uzun sürer ve bağlantı zaman aşımı verebilir: bitince bir kez daha çalıştır ("0 tanesi önbellekte yok" görmelisin).
- Sonradan eklenen analizler kodda ve PLAN'da "SONRADAN EKLENDİ" diye işaretlenir (ör. `lr_baskiya_duyarsiz`, `sans` satırı).
- Windows Smart App Control bir DLL'i engellerse güvenlik ayarını değiştirme, kullanıcıya söyle.

## 7. Sıradaki adımlar (öncelik sırası)

1. **Kullanıcı kitap gönderirse önce onu işle** (Faz A, 20 Ara'ya kadar). 9 Ara: Servet-i Fünun veritabanından 262 sayfa indirildi
   (`data/yerel/raw/servetifunun/birlesik/`, KITAP_LISTESI §5); kullanıcı Opus'a çevirtip gönderecek. Gelince §4 kontrolü + `works.csv`. Değerli adaylar: Salon Köşelerinde'nin
   sonraki tefrikaları (Safvet Ziya'yı 20 pasajdan büyütür), 
   Tanzimat'ı uzatacak metinler, Millî Edebiyat 2. yazar.
2. ✅ **Eylül 'idi' sorusu** (9 Ara): Osmanlıca tefrika ~%4 ayrı, TDK ~%0,7 → Rauf zaten bitişik yazıyor, TDK kalanı
   birleştirmiş (`reports/eylul_osmanlica_idi.md`). YZ çevrimyazılarındaki ~1:1 oran
   taramayla doğrulandı (15/15 vaka aynı) → Halit/Safvet gerçekten ayrı yazıyor. Sonuçlar README.md'de.
3. **Faz B kalanlar** (PLAN §3 Faz B; hepsi `evaluate` tek komutuyla üretilmeli):
   a. Duyarlılık: YZ çevrimyazıları çıkarılınca (Halit Ziya + Safvet Ziya çıkınca Servet-i Fünun tek yazara iner →
      değerlendirilemez; bunu raporda açıkça söyle, belki "yalnız Mai ve Siyah 1 (%0,55) kalsın" varyantı) · Ahmet
      Hikmet Servet-i Fünun sayılınca · yazar başına tavan 30/60/sınırsız.
   b. "eski (Tanzimat+SF) / yeni (EC)" iki sınıflı aynı değerlendirme.
   c. Grafikler (`reports/`; önce `dataviz` becerisini oku): karışıklık matrisi, katsayılar, dönemlere göre 4–5 özellik
      kutu grafiği, yazar başına doğruluk.
   d. Tahmin başına en etkili 3 özellik + Türkçe cümle şablonu (`shared/features.json`'dan).
4. 20 Ara: dondurma (`corpus build` + `features derlem` + `evaluate`, `git tag derlem-v1`).
5. Faz C (model JSON + TS tahmini, 1e-9 eşdeğerlik) → Faz D (web: Dedektif + Laboratuvar, çevrimdışı) → Faz E (rapor).

**Yeni sohbet için öneri:** "HANDOFF.md'yi oku" diye başla. Kitap yoksa doğrudan "Faz B duyarlılık analizleriyle devam
et" denebilir. 3a'daki YZ duyarlılık analizinin nasıl kurulacağı (Servet-i Fünun tek yazara iniyor) kullanıcıya kısaca
sorulmalı ya da varyant önerilmeli.
