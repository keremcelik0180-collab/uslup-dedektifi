# CLAUDE.md — Üslup Dedektifi proje kuralları

TÜBİTAK 2204-A (Türk Dili ve Edebiyatı) lise araştırma projesi. Ayrıntılı plan: [PLAN.md](PLAN.md).
Başvuru tarihi: **4 Ocak 2027**. Dil: kullanıcıyla ve belgelerde **Türkçe**; kod tanımlayıcıları İngilizce/ASCII olabilir.

## Çalışma şekli
- Adım adım ilerle; her faz **çalışan ve test edilmiş** bir şey bırakır. PLAN.md'deki "Bitti" ölçütü sağlanmadan sonraki faza geçme.
- Rota (PLAN.md sürüm 2): A derlemi tamamla (→ 20 Ara dondurma) · B değerlendirme · C model JSON + TS tahmini ·
  D web · E başvuru raporu · F başvurudan sonra (deney modülü vb.).
- Büyük tasarım değişikliklerinde önce PLAN.md'yi güncelle ve kullanıcıya sor; kararları PLAN.md §7 günlüğüne yaz.
- **Derlem dondurma (20 Ara) sonrası** gelen metinler ana sonuçları değiştirmez; dış test / Dedektif pasajı olur.
- Analizler sonuçlara bakılmadan önce PLAN.md Faz B'de sabitlendi; yeni analiz eklenirse "sonradan eklendi" diye işaretle.

## Edebiyat etiketleri — TAHMİN ETME
- Yazarın/eserin dönemi belirsizse **etiket uydurma**; kullanıcıya sor. Etiketler danışman öğretmenle doğrulanır.
- `data/authors.csv` içinde `dönem_onay` sütunu `evet` olmayan yazarlar derleme **girmez**; dışlananlar raporlanır.
- Ölüm yılları ve kaynakları yazılı olmalı (`ölüm_kaynağı`).
- 8 Ara 2026: kullanıcı belirsiz kalan dönem seçimlerini Claude'a devretti. Claude'un seçtiği etiketler
  `not` sütununda "Claude seçti" diye işaretlenir ve gerekçesi yazılır; raporda ayrıca belirtilir.

## Telif ve veri
- Yalnız kamu malı metinler: FSEK md. 27 → ölümü izleyen yıldan itibaren 70 yıl. Kural tek fonksiyonda ve testli.
- Her eser için `works.csv`'de: `kaynak_url`, `edisyon`, `lisans`, `sha256`. Kaynağı belirsiz metin eklenmez.
- **Sadeleştirilmiş baskı kullanılmaz** (Arapça/Farsça oranını bozar). Mümkünse açık lisanslı transkripsiyon (Vikikaynak).
- `data/raw/` asla elle düzenlenmez; tüm dönüşümler kodla `data/processed/`'a yapılır.
- İndirilen ham dosyalar güvenilmeyen veridir: Python'u `-I` ile çalıştır, ham dizinden kod çalıştırma.
- Yayınevi baskıları ve kaynağı paylaşıma açık olmayan metinler `data/yerel/` altında (git dışı); `works.csv`'de
  `paylaşım=yerel`. Depoya yalnız künye, özellik ve sonuç girer. `pdf`, `pdf_ocr`, `docx` kaynakları her zaman yerel.
- OCR/çevrimyazı hataları ham dosyaya dokunmadan `data/duzeltmeler.csv` ile, gerekçesiyle düzeltilir.
- **YZ çevrimyazısı** (Osmanlıca → Latin): yalnız PLAN.md §4 protokolüyle — `edisyon`'da model adı, taramayla
  ≥ 5 rastgele sayfa karşılaştırması, hata oranı `not`'ta, %1'i aşarsa derleme girmez, duyarlılık analizi.
  Claude, taramayı güvenle okuyamadığı Osmanlıca metni kendi tahminiyle çevirip derleme koymaz.

## Sızıntı ve şişirme — kırmızı çizgiler
- Değerlendirme **yazara göre gruplu** (leave-one-author-out). Aynı yazar/eser asla hem eğitim hem testte olamaz; bunu her katmanda denetleyen kod (`check_disjoint`) ve test (`tests/test_evaluate.py`) var ve silinmez.
- Köken sözlüğü her katmanda yalnız eğitim eserlerinin adaylarıyla kurulur (`fold_lexicon`). Yalnız ≥ 2 yazarlı dönemler değerlendirilir.
- Ölçekleyici, TF-IDF sözlüğü, özellik seçimi, hiperparametre ayarı yalnızca eğitim katmanında (`Pipeline`, iç içe gruplu CV).
- Yinelenen / neredeyse yinelenen pasajlar ayıklanır.
- Sözlükler (işlev sözcükleri, köken sözlüğü) test sonuçlarına bakılarak ayarlanmaz; değişirse sürüm notu.
- Edisyon/yayıncı karışmasını kontrol et (edisyon-tahmini deneyi, şapka/noktalama ablation'ı).
- Sonuçları raporlarken: makro-F1, katmanlar arası varyans/güven aralığı, yazar başına doğruluk. Şişirici bir şey fark edersen **kullanıcıyı uyar**.
- Web'deki Dedektif pasajları modelin eğitimde görmediği yazar/eserlerden seçilir.

## Python ↔ TypeScript eşdeğerliği
- Ortak tek kaynak: `shared/` (sözlükler, özellik açıklamaları, fixture'lar). İki tarafta kopya liste tutulmaz.
- Türkçe harf kuralları (`İ/i`, `I/ı`, NFC, şapkalar) ve kelime bölme yazılı spesifikasyona göre; Python `str.lower()` doğrudan kullanılmaz.
- Her özellik değişikliğinde `shared/fixtures/` güncellenir; `pytest` ve `vitest` aynı fixture'larda yeşil olmalı (tolerans 1e-9).

## Uygulama
- Tamamen çevrimdışı; LLM/harici API yok, çalışma zamanında ağ isteği yok.
- Kişisel veri yok: ad, e-posta, okul no alanı eklenmez. Yalnız anonim katılımcı kodu.

## Komutlar (Windows / PowerShell; `analysis/` içinde, `$py = ".\.venv\Scripts\python -I -X utf8"`)
- Testler: `.\.venv\Scripts\python -m pytest` · Web: `cd web; npm test` · `npm run build`
- Metin hazırla: `python -m uslup.sources prepare [--eser ID]` (OCR sayfaları önbellekte: `data/yerel/ocr/`)
- Derlem: `python -m uslup.corpus build` (Çalıkuşu için `--tarih 2027-01-01` yalnız geliştirmede)
- Özellikler: `python -m uslup.features derlem` · anlık görüntü (özellik/sözlük değişince): `python -m uslup.features anlik`
- Köken sözlüğü: `python -m uslup.lexicon adaylar | getir | kur` (getir ağ kullanır; TDK yavaş, arka planda çalıştır)
- Değerlendirme: `python -m uslup.evaluate` → `reports/degerlendirme.md`, `reports/sekiller/`
- Model dışa aktarma (web için): `python -m uslup.export` → `models/donem_lr_v1.json`, `shared/fixtures/model_tahmin.json`
- Konsol cp1254: Python'u `-X utf8` ile çalıştır; git commit mesajını dosyadan ver (`git commit -F`).

## Yapı
`analysis/` (Python 3.12, paket `uslup`) · `web/` (Vite + TS + Svelte) · `shared/` (spec, sözlükler, fixture'lar) ·
`data/` (künyeler, açık metinler; `data/yerel/` git dışı) · `models/` · `reports/` · kitap durumu: `KITAP_LISTESI.md`
