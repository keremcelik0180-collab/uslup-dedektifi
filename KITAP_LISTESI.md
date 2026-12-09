# Kitap Listesi — derlem için istenen metinler

> Güncel: 8 Aralık 2026 · **Derlem dondurma: 20 Aralık** (sonra gelenler dış test / Dedektif pasajı olur)
> Plan: [PLAN.md](PLAN.md) Faz A

## 1. Dönemlere göre durum

Değerlendirme **yazara göre** yapılıyor (model test yazarını hiç görmüyor). Bu yüzden bir döneme **yeni yazar**
eklemek, aynı yazarın yeni eserinden çok daha değerli. Hedef: her dönemde ≥ 3 yazar, yazar başına ≥ 30 sayfa.

| Dönem | Yazar | Derlemdeki metin | Durum |
|---|---|---|---|
| Tanzimat | Ahmet Mithat | Felâtun Bey ile Râkım Efendi (Ötüken, ilk bölüm, ~2.300 kelime) | ⚠️ kısa |
| Tanzimat | Recaizade Mahmut Ekrem | Araba Sevdası (Özgür Yayınları, orijinal metin, tam roman ~44.500 kelime) | ✅ Can parçası çıkarıldı (dili güncellemiş) |
| Tanzimat | Nabizade Nazım | Karabibik (Anadolu Üniv., tam metin) | ✅ |
| Servet-i Fünun | Halit Ziya | Mai ve Siyah 1–3. kısım (YZ çevrimyazısı, s. 1–416) | ✅ tam roman; 2. ve 3. kısım %1,7 hatalı, kullanıcı kararıyla derlemde (§4) |
| Servet-i Fünun | Mehmet Rauf | Eylül (TDK 2024, tam metin, ~68.700 kelime) | ✅ |
| Servet-i Fünun | — | **3. yazar yok** | ❌ en acil |
| Millî Edebiyat | Ahmet Hikmet | Çağlayanlar (KTB 1987, OCR) | ✅ tek yazar → değerlendirme dışı |
| Millî Edebiyat | Reşat Nuri | Çalıkuşu (Nurgök 1962, OCR, 60 sayfa) | ⏳ 1 Ocak 2027'de kamu malı → dış test |
| Millî Edebiyat | Ömer Seyfettin | Vikikaynak hikâyeleri | ⏳ hangi baskıdan geldiği doğrulanmalı |
| Erken Cumhuriyet | Esendal · Sabahattin Ali · Sait Faik | Otlakçı · Kuyucaklı Yusuf · Semaver (YKY) | ✅ yeterli, yeni metin gerekmez |

## 2. Öncelik sırası (20 Aralık'a kadar)

| # | Ne | Neden | Alternatif |
|---|---|---|---|
| 1 | ~~Mai ve Siyah 3. kısım~~ | ✅ geldi (8 Ara) | — |
| 2 | **Servet-i Fünun 3. yazar:** Safvet Ziya — *Salon Köşelerinde* (9 Ara: 1. tefrika YZ çevrimyazısı derlemde, hata %1,49, kullanıcı kararıyla; sonraki tefrikalar taramada var) | Dönem değerlendirmesi 2 yazarla çok kırılgan | Ahmet Hikmet — *Haristan ve Gülistan* (1901) |
| 3 | ~~Eylül'den daha fazla sayfa~~ | ✅ TDK baskısı geldi (8 Ara) | — |
| 4 | **Felâtun Bey** ve **Araba Sevdası**'ndan orta/son sayfalar | Tanzimat yazarlarının ikisi çok kısa | Ahmet Mithat — *Hasan Mellah*, *Henüz On Yedi Yaşında* |
| 5 | Tanzimat yeni yazar: Şemsettin Sami — *Taaşşuk-ı Talat ve Fitnat* (Can, açıklamalı orijinal, ISBN 9789750749414) | 4. yazar sonucu sağlamlaştırır | Fatma Aliye — *Muhadarat*; Mizancı Murat — *Turfanda mı Yoksa Turfa mı?* |
| 6 | Ömer Seyfettin'in **baskı künyesi** (Vikikaynak sayfalarının kaynağı) | Doğrulanırsa Millî Edebiyat 2. yazar olur | Ömer Seyfettin'in orijinal metinli bir baskısı |

Safvet Ziya, Fatma Aliye, Mizancı Murat eklenirse dönem etiketlerini ben öneririm (`authors.csv`'de "Claude seçti").

## 3. Kaynak nasıl seçilir?

**Kullanılır:** "Orijinal Metin", "Özgün Metin", "Açıklamalı Orijinal Metin" baskıları · editör notunda "dile
dokunulmadı, yalnız imla/harf çevirisi" diyen baskılar · zor kelimeleri dipnotta açıklayan baskılar ·
1928–1965 arası Latin harfli eski baskıların taramaları (archive.org, Google Books tam görünüm, HathiTrust;
Kanaat, Hilmi, İnkılâp, Semih Lûtfi, Remzi Kitabevi) · Osmanlıca baskıların **YZ çevrimyazısı** (aşağıda).

**Kullanılmaz:** "Günümüz Türkçesiyle", "Sadeleştirilmiş", "Sadeleştiren: …" baskıları · kelimelerin günümüz
karşılıklarıyla değiştirildiği baskılar · künyesi belli olmayan e-kitaplar.

**Ne kadar:** eser başına 30–40 sayfa, tercihen başlangıç/orta/son olmak üzere üç yerden. Önsöz ve sözlük gerekmez.
**Biçim:** metinli PDF en iyisi; taranmış PDF ya da düz, gölgesiz sayfa fotoğrafı da olur (OCR yapılır).

## 4. Osmanlıca baskılar ve YZ çevrimyazısı

Mai ve Siyah, Osmanlıca ilk baskının taramasından **Claude Opus 5.5** ile Latin harfine aktarıldı. Bu yöntem
raporda açıkça yazılır ve şu koşullarla kullanılır (ayrıntı: PLAN.md §4):

- Word dosyasında kitap sayfa işaretleri `[s. 18]` biçiminde kalsın; başa model adı ve tarih yazılsın.
- Sadeleştirme yok: Arapça/Farsça kelimeler, izafetler (`şaşaa-i fevkalâde`), eski ekler aynen kalır.
- Her dosya taramayla en az 5 rastgele sayfada karşılaştırılır; hata oranı %1'i aşarsa derleme girmez.
- Taramanın da gönderilmesi gerekir (karşılaştırma için).

Kontrol sonuçları:
- Mai ve Siyah 1. kısım — s. 1, 18, 79, 45, 134 → 723 kelimede 4 hata (%0,55) → **derlemde**.
- Mai ve Siyah 2. kısım (Claude Sonnet 5.5) — s. 149, 171, 222, 234, 278 → 834 kelimede 14 hata (%1,7) → kural dışı kaldı ama **kullanıcı kararıyla derlemde** (raporda sınırlılık).
  Metinde 434 `[?]` ve 1 `[okunamadı]` işareti var. Hatalar bunların çevresinde yoğun ama işaretsiz hata da var
  (ör. s. 171 "yer bilmek" yerine "verebilmek", "sonra Gautier'ler" yerine "sonra gelenleri").
- Mai ve Siyah 3. kısım (Opus 5.5) — s. 289, 323, 362, 374, 411 → 787 kelimede 13 hata (%1,7) → kullanıcı kararıyla
  derlemde. s. 417–418 el yazısı ve silik; çevirmen okuyamadı, alınmadı.
  Yeniden denenecekse: sayfaları tek tek ve yüksek çözünürlükte vermek, emin olunamayan kelimeyi tahmin etmeden işaretlemek.

## 5. Kullanılamayanlar (kayıt için)

| Kaynak | Neden |
|---|---|
| Mai ve Siyah — Ötüken 2024, İnkılâp 1988 | Sadeleştirilmiş ("matbaa" → "basımevi") |
| İntibah (Ötüken), Araba Sevdası (eski baskı), Sergüzeşt (Bordo Siyah) | Sadeleştirilmiş |
| Çalıkuşu — CepSitesi e-kitabı | Bozuk ("ş" → "s"), künyesiz |
| İntibah, Cezmi, Bir Şi'r-i Hayal — Osmanlıca taramalar | Henüz çevrimyazısı yok (§4 ile yapılabilir) |
| Felâtun Bey — Can önizlemesi | Ötüken parçasıyla aynı sayfalar; edisyon karşılaştırması için saklandı |
| Aşk-ı Memnu, Ömer Seyfettin — Vikikaynak | Hangi baskıdan geldiği belirsiz; doğrulanana kadar dışarıda |
