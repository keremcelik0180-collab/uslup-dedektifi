# CLAUDE.md — Üslup Dedektifi proje kuralları

TÜBİTAK 2204-A (Türk Dili ve Edebiyatı) lise araştırma projesi. Ayrıntılı plan: [PLAN.md](PLAN.md).
Başvuru tarihi: **4 Ocak 2027**. Dil: kullanıcıyla ve belgelerde **Türkçe**; kod tanımlayıcıları İngilizce/ASCII olabilir.

## Çalışma şekli
- Adım adım ilerle; her aşama **çalışan ve test edilmiş** bir şey bırakır. PLAN.md'deki "Bitti" ölçütü sağlanmadan sonraki aşamaya geçme.
- Sıra: derlem + 2 dönemlik pilot → özellikler + testler → değerlendirme → dışa aktarma → web → deney modülü.
- Büyük tasarım değişikliklerinde önce PLAN.md'yi güncelle ve kullanıcıya sor.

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

## Sızıntı ve şişirme — kırmızı çizgiler
- Değerlendirme **yazara göre gruplu** (leave-one-author-out). Aynı yazar/eser asla hem eğitim hem testte olamaz; bunu her katmanda assert eden test var ve silinmez.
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

## Komutlar (Windows / PowerShell)
- Python: `cd analysis; .\.venv\Scripts\python -m pytest`
- Web: `cd web; npm run build` · `npm test`

## Yapı
`analysis/` (Python 3.12, paket `uslup`) · `web/` (Vite + TS + Svelte) · `shared/` · `data/` · `models/` · `reports/`
