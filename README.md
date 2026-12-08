# Üslup Dedektifi

Telif süresi dolmuş Türkçe edebî düzyazıdan dönem/yazar etiketli bir derlem, bir pasajın edebî dönemini
ölçülebilir dil özelliklerinden **açıklanabilir** biçimde tahmin eden bir model ve bunu öğreten çevrimdışı bir
web uygulaması. TÜBİTAK 2204-A lise araştırma projesi (başvuru: 4 Ocak 2027).

- Plan, durum ve rota: [PLAN.md](PLAN.md)
- Proje kuralları: [CLAUDE.md](CLAUDE.md)
- İstenen kitaplar: [KITAP_LISTESI.md](KITAP_LISTESI.md)
- Özellik ve metin kuralları: [shared/spec/](shared/spec/)
- Son değerlendirme: [reports/degerlendirme.md](reports/degerlendirme.md)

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
