# Üslup Dedektifi

Telif süresi dolmuş Türkçe edebî düzyazıdan dönem/yazar etiketli açık bir derlem, metnin dönemini
ölçülebilir dil özelliklerinden **açıklanabilir** biçimde tahmin eden bir model ve bunu öğreten
çevrimdışı bir web uygulaması. TÜBİTAK 2204-A lise araştırma projesi.

- Plan ve aşamalar: [PLAN.md](PLAN.md)
- Proje kuralları: [CLAUDE.md](CLAUDE.md)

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
npm run build
```
