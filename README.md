# Üslup Dedektifi

Telif süresi dolmuş Türkçe edebî düzyazıdan dönem/yazar etiketli bir derlem, bir pasajın edebî dönemini
ölçülebilir dil özelliklerinden **açıklanabilir** biçimde tahmin eden bir model ve bunu öğreten çevrimdışı bir
web uygulaması. TÜBİTAK 2204-A lise araştırma projesi (başvuru: 4 Ocak 2027).

- Plan, durum ve rota: [PLAN.md](PLAN.md)
- Proje kuralları: [CLAUDE.md](CLAUDE.md)
- İstenen kitaplar: [KITAP_LISTESI.md](KITAP_LISTESI.md)
- Özellik ve metin kuralları: [shared/spec/](shared/spec/)
- Son değerlendirme: [reports/degerlendirme.md](reports/degerlendirme.md)

## Güncel sonuçlar (9 Aralık 2026, derlem dondurulmadan önce)

Görev: bir pasajın dönemini tahmin etmek (Tanzimat / Servet-i Fünun / Erken Cumhuriyet). Millî Edebiyat'ta tek
yazar olduğu için bu dönem değerlendirmeye girmiyor. Değerlendirme **yazar dışarıda** yapılıyor: her katmanda bir
yazar bütünüyle test için ayrılıyor, aynı yazar hiçbir zaman hem eğitimde hem testte olmuyor. 9 yazar, 9 katman,
yazar başına en çok 60 pasaj (toplam 453), tohum 2027. %95 güven aralığı yazarların küme bootstrap'ıyla (2000 tekrar)
hesaplandı. 11 Aralık: `ek_mekte` eski imlayı (`-makda/-mekde`) da sayacak şekilde düzeltildi (özellik sürümü 2),
sayılar buna göre güncellendi; önceki sürümde LR 0,639 idi. Ayrıntılar: [reports/degerlendirme.md](reports/degerlendirme.md).

| model | makro-F1 | %95 GA | doğruluk | yazar oylaması |
|---|---|---|---|---|
| **`lr`**: lojistik regresyon, 55 açıklanabilir özellik (ana model, önceden belirlendi) | **0,626** | 0,502–0,733 | 0,638 | 7/9 |
| `lr_noktalamasiz`: noktalama özellikleri yok | 0,622 | 0,474–0,740 | 0,634 | 7/9 |
| `lr_izafetsiz`: tireli izafet sayımı yok | 0,591 | 0,473–0,692 | 0,600 | 7/9 |
| `lr_baskiya_duyarsiz`: noktalama, izafet ve idi/imiş/ise/iken/ile yok *(sonradan eklendi)* | 0,483 | 0,357–0,610 | 0,499 | 7/9 |
| `karakter`: karakter 2–4-gram TF-IDF + LR | 0,563 | 0,363–0,722 | 0,598 | 6/9 |
| `agac`: karar ağacı, 55 özellik | 0,553 | 0,415–0,693 | 0,581 | 6/9 |
| şans düzeyi (sınıf paylarına göre beklenen) | 0,332 | — | 0,333 | — |

- Açıklanabilir 55 özellikli LR, kara kutuya daha yakın karakter n-gram modelinden daha iyi sonuç veriyor.
- Yazar başına doğruluk (`lr`) 0,30 ile 0,88 arasında değişiyor. Yanlış bilinen iki yazar var: Mehmet Rauf (%37) ve
  Recaizade (%30). İkisi de Erken Cumhuriyet'e kayıyor.
- En etkili özellikler: virgül, tireli izafet, ayrı yazılan "idi", noktalı virgül, -mekte, cümle uzunluğu,
  Arapça/Farsça köken oranı.
- Yeniden üretim: testler yeşil (pytest 161, vitest 107). `python -m uslup.evaluate` aynı sonucu verdi (~2 dk).

**Sınırlılıklar.** Okurken şunları göz önünde tutun:
- *Baskı ile dönem karışıyor.* Bütün Erken Cumhuriyet metinleri YKY baskısı. Servet-i Fünun'un 2 yazarı YZ
  çevrimyazısı. Edisyon (baskı) tahmini dönem etkisi çıkarıldıktan sonra bile 1,000 tutuyor. Bu yüzden modelin
  dönemi mi, baskıyı mı öğrendiği tam olarak ayrılamıyor. Baskıya duyarlı özellikler çıkarılınca makro-F1 0,52'ye
  düşüyor ama şansın üstünde kalıyor.
- *YZ çevrimyazılarının üçünde hata oranı %1'i aşıyor* (%1,49–1,7).
- *Veri az.* Ahmet Mithat 13 pasaj, Safvet Ziya 20 pasaj. Güven aralıkları geniş.
- *Eylül ve "idi".* Osmanlıca ilk yayınla karşılaştırıldı: Mehmet Rauf "idi"yi zaten çoğunlukla bitişik yazıyor
  (~%4 ayrı). TDK baskısı kalan ayrı "idi"leri de birleştirmiş (~%0,7). YZ çevrimyazılarındaki yüksek ayrı "idi" payının
  taramaya sadık olduğu doğrulandı (15/15 vaka). Yani bu fark yazarlar arasında gerçek bir üslup farkı. Ayrıntı:
  [reports/eylul_osmanlica_idi.md](reports/eylul_osmanlica_idi.md).

## Kurulum (Windows)

```powershell
cd analysis
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\.venv\Scripts\python -m pytest
```

```powershell
cd web
npm install
npm test
npm run build
```

Taranmış PDF'ler için Tesseract 5 ve Türkçe dil verisi gerekir (`USLUP_TESSERACT`, `USLUP_TESSDATA`).

## Baştan sona üretim (`analysis/` içinde)

```powershell
.\.venv\Scripts\python -I -X utf8 -m uslup.sources prepare
.\.venv\Scripts\python -I -X utf8 -m uslup.corpus build
.\.venv\Scripts\python -I -X utf8 -m uslup.features derlem
.\.venv\Scripts\python -I -X utf8 -m uslup.evaluate
```

Yayınevi baskıları telif ve lisans nedeniyle depoda değildir (`data/yerel/`, git dışı). Depoda her eserin künyesi
(`data/works.csv`), açık lisanslı metinler ve sonuçlar bulunur.
