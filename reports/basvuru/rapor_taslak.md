# Başvuru raporu taslağı (16 Aralık 2026)

> **Çalışma kopyasıdır.** Son metin TÜBİTAK "Proje Yazım Şablonu"na aktarılır (PDF, tüm başlıklar dâhil 2–20 sayfa).
> - **[ÖĞRENCİ]**: öğrenci ve danışman yazar. **[DONDURMA]**: sayı 20 Aralık'tan sonra güncellenir.
> - Yöntem bölümü Claude'un taslağıdır. Öğrenci kendi cümleleriyle yeniden yazmalı ve her adımı anlatabilmelidir.
> - Öğrenci, danışman ve okul adı bu dosyaya yazılmaz (depo herkese açık).

## Proje adı (en fazla 15 kelime)

Üslup Dedektifi: Türk Edebiyatında Dönemlerin Ölçülebilir Üslup Özellikleriyle Belirlenmesi

## Özet (150–250 kelime) [DONDURMA]

Bu projede, bir edebî metnin yazıldığı dönemin, yazarı bilinmeden yalnızca ölçülebilir üslup özelliklerinden ne ölçüde belirlenebileceği araştırılmıştır. Tanzimat, Servet-i Fünun ve Erken Cumhuriyet dönemlerine ait, telif süresi dolmuş roman ve hikâyelerden bir derlem oluşturulmuş; sadeleştirilmiş baskılar derleme alınmamıştır. Metinler pasajlara bölünmüş ve her pasaj için cümle uzunluğu, Arapça ve Farsça kökenli kelime oranı, izafet kullanımı, ekler ve işlev sözcükleri gibi 55 açıklanabilir özellik hesaplanmıştır. Dönem tahmini için lojistik regresyon kullanılmış; sonuçlar karar ağacı ve karakter dizilerine dayalı bir modelle karşılaştırılmıştır. Modelin dönem yerine yazarı tanımasını önlemek için her yazar sırayla eğitimin dışında bırakılmış ve model hiç görmediği yazarın metinleriyle sınanmıştır. On bir yazardan alınan 565 pasajda makro-F1 değeri 0,61 (%95 güven aralığı 0,52-0,68) bulunmuş, şans düzeyi 0,33 olarak hesaplanmıştır. Pasaj tahminlerinin çoğunluğuna bakıldığında on bir yazarın dokuzunun dönemi doğru belirlenmiştir. Noktalama özellikleri çıkarıldığında başarı 0,51'e, baskıdan etkilenebilen bütün özellikler çıkarıldığında ise 0,44'e düşmüştür. Bulgular, üslup özelliklerinin edebî dönem hakkında şans düzeyinin üzerinde bilgi taşıdığını, ancak baskı ve yazım farklarının sonucu etkileyebildiğini göstermektedir. Çalışma, edebiyat tarihindeki dönem ayrımlarının sayısal ve açıklanabilir ölçütlerle incelenmesine katkı sunmaktadır.

**Anahtar kelimeler:** üslup bilimi, edebî dönem, Türk romanı ve hikâyesi, söz varlığı, makine öğrenmesi

## Proje amacı [ÖĞRENCİ]

Yanıtlanacak sorular (rehber: genel konu ve tarihçe anlatımından kaçının):
- Hangi problem çözülüyor? Dönem ayrımları ders kitaplarında nitel anlatılıyor ("ağır dil", "uzun cümle"). Bunlar ölçülebilir mi?
- Somut hedefler: (1) denetlenebilir bir derlem, (2) açıklanabilir özellikler, (3) görülmemiş yazarda sınama,
  (4) baskı farkının etkisini ölçme.

## Giriş [ÖĞRENCİ]

Gerekenler:
- En az 5–8 kaynak: Türkçede yazar/dönem/tür sınıflandırma, stilometri, dilde sadeleşme, dönemlerin dil özellikleri.
  Her kaynağı açıp okuyun; yalnız yapay zekânın verdiği bir künyeyi kaynakçaya koymayın.
- Benzer çalışmalardan farkı. Kaynak taramasıyla doğrulanacak aday noktalar: yazar dışarıda sınama, iki baskının karşılaştırılması,
  öğrencinin anlayabileceği özellikler.
- Bölüm sonunda araştırma sorusu ve hipotez.

**Araştırma sorusu (projenin başında belirlendi):** Tanzimat, Servet-i Fünun ve Cumhuriyet düzyazısı, modelin hiç görmediği
bir yazar üzerinde yalnız üslup özellikleriyle ne ölçüde ayırt edilebilir; ayrımı en çok hangi özellikler taşır?

**Hipotez [ÖĞRENCİ]:** Çalışmanın başındaki beklentinizi yazın. Sonuca bakarak hipotez uydurmayın; başta yazılı bir
hipotez yoksa yalnız araştırma sorusunu verin.

---

## Yöntem (Claude taslağı)

### 1. Araştırma deseni

Çalışma nicel bir metin incelemesidir. Derlemdeki her pasajdan sayısal üslup özellikleri çıkarılmış, bu özelliklerle
pasajın dönemini tahmin eden modeller kurulmuş ve modeller eğitimde hiç yer almayan yazarların metinlerinde sınanmıştır.
İnsanlardan veri toplanmamıştır; anket, görüşme veya sınıf uygulaması yapılmamıştır.

### 2. Derlem

**Seçim ölçütleri.** Bir eser şu koşulların tümünü sağlıyorsa derleme alınmıştır:
1. Türü roman veya hikâyedir. Deneme ve makale, tür farkı dönem farkıyla karışmasın diye alınmamıştır.
2. Yazarının ölümünün üzerinden 70 yıl geçmiştir (5846 sayılı Fikir ve Sanat Eserleri Kanunu, md. 27).
3. Dili sadeleştirilmemiştir. Sadeleştirme Arapça ve Farsça kökenli kelime oranını doğrudan değiştirir. Baskının
   sadeleştirilip sadeleştirilmediği belirlenemiyorsa eser alınmamıştır.
4. Yazarının dönem etiketi belirlenmiştir.

Aynı eserin iki baskısı varsa yalnız biri kullanılmıştır.

**Dönem etiketleri.** Etiket, yazarın edebiyat tarihinde yer aldığı döneme göre verilmiştir. Tablo 1'de yıldızla gösterilen
beş yazarın etiketi yapay zekâ aracının önerisiyle belirlenmiş ve gerekçesi kaydedilmiştir; diğerleri danışman öğretmenle
kararlaştırılmıştır. **[Danışman beş yıldızlı etiketi onaylarsa bu cümle değiştirilecek.]**

**Tablo 1.** Derlemdeki yazar ve eserler [DONDURMA]

| Dönem | Yazar | Eser (kullanılan baskı) | Kelime | Pasaj | Değerlendirmede |
|---|---|---|---:|---:|---:|
| Tanzimat | Ahmet Mithat | Felâtun Bey ile Râkım Efendi (Ötüken 2022; bir bölümü) | 2.341 | 13 | 13 |
| Tanzimat | Recaizade Mahmut Ekrem | Araba Sevdası (Özgür) | 45.998 | 346 | 60 |
| Tanzimat | Nabizade Nazım* | Karabibik (Anadolu Üniversitesi) | 7.182 | 61 | 60 |
| Tanzimat | Samipaşazade Sezai* | Mihriban, Musahabe-i Edebiye (Servet-i Fünun dergisinden çevrimyazı) | 5.314 | 45 | 45 |
| Servet-i Fünun | Halit Ziya Uşaklıgil | Mai ve Siyah, üç kısım (Osmanlıca baskıdan çevrimyazı) | 69.850 | 646 | 60 |
| Servet-i Fünun | Mehmet Rauf | Eylül (Türk Dil Kurumu 2024) | 69.930 | 489 | 60 |
| Servet-i Fünun | Safvet Ziya* | Salon Köşelerinde, üç tefrika (Servet-i Fünun dergisinden çevrimyazı) | 8.269 | 97 | 60 |
| Servet-i Fünun | Tevfik Fikret* | Vedia'dan Bir Parça, Tarlada, Meftur-ı Gayret (Servet-i Fünun dergisinden çevrimyazı) | 3.241 | 27 | 27 |
| Erken Cumhuriyet | Memduh Şevket Esendal* | Otlakçı (Yapı Kredi 2023) | 30.130 | 315 | 60 |
| Erken Cumhuriyet | Sabahattin Ali | Kuyucaklı Yusuf (Yapı Kredi 2003) | 54.348 | 526 | 60 |
| Erken Cumhuriyet | Sait Faik Abasıyanık | Semaver (Yapı Kredi 2010) | 21.139 | 190 | 60 |
| **Toplam** | 11 yazar | 14 eser (22 metin dosyası) | **317.742** | **2.755** | **565** |

Millî Edebiyat ve Fecr-i Âti dönemleri incelemeye alınmamıştır. Yazar dışarıda sınama için bir dönemde en az iki yazar
gerekir; bu dönemlerde ölçütlere uyan yeterli metin bulunamamıştır.

**Metinlerin hazırlanması.** Metinler PDF dosyalarından, taranmış sayfalardan veya çevrimyazı belgelerinden alınmış;
sayfa numaraları, dipnotlar ve yayıncı açıklamaları programla ayıklanmıştır. Saptanan metin hataları asıl dosya
değiştirilmeden ayrı bir düzeltme listesinde, gerekçesiyle tutulmuştur.

**Yapay zekâ ile çevrimyazı.** *Mai ve Siyah*, *Salon Köşelerinde* ile Tevfik Fikret ve Samipaşazade Sezai'nin dergide kalmış metinleri için sadeleştirilmemiş ve kullanılabilir bir Latin harfli
baskıya ulaşılamadığından, Osmanlıca taramalar yapay zekâ modelleriyle (Claude Opus 5.5; *Mai ve Siyah*'ın 2. kısmı için
Claude Sonnet 5.5) Latin harflerine çevrilmiştir. Her metnin beş sayfası veya sütunundan alınan bölümler taramayla
kelime kelime karşılaştırılmıştır. Sayfalar rastgele seçilmiştir; yalnız 1. kısımda beş sayfanın üçü ilk denetimde elle seçilmiştir. Bu karşılaştırma da yapay zekâ ile yapılmıştır. **[Osmanlıca bilen bir kişi birkaç sayfaya bakarsa buraya eklenecek.]**

**Tablo 2.** Çevrimyazı kontrolü

| Metin | Kontrol edilen kelime | Hata | Oran |
|---|---:|---:|---:|
| Mai ve Siyah, 1. kısım | 723 | 4 | %0,55 |
| Mai ve Siyah, 2. kısım | 834 | 14 | %1,7 |
| Mai ve Siyah, 3. kısım | 787 | 13 | %1,7 |
| Salon Köşelerinde, 1. tefrika | 536 | 8 | %1,5 |
| Salon Köşelerinde, 2.–3. tefrika | 662 | 3 | %0,45 |
| Tevfik Fikret, üç hikâye | 564 | 5 | %0,89 |
| Samipaşazade Sezai, iki metin | 628 | 5 | %0,80 |

Çalışmanın başında hata sınırı %1 olarak konmuştur. *Mai ve Siyah*'ın 2. ve 3. kısımları ile *Salon Köşelerinde*'nin 1. tefrikası bu sınırı aşmıştır. Servet-i Fünun dönemini yeterli
yazarla temsil edebilmek için bu metinler yine de kullanılmış ve durum bir sınırlılık olarak kabul edilmiştir. Etkisi,
çevrimyazı metinler çıkarılarak yapılan ek değerlendirmeyle ölçülmüştür. **[Bu analiz henüz yapılmadı; yapılmazsa cümle silinecek.]**

### 3. Pasajlara bölme

Her eserde ardışık paragraflar, toplam en az 60 kelime olana kadar birleştirilmiştir. Böylece kısa diyalog satırları tek
başına örnek olmamıştır. Bir pasaj hiçbir zaman iki eserin metnini içermez. Beş kelimelik dizilerin ortaklığına göre %80 veya
daha fazla örtüşen pasajlar yinelenen sayılmış ve aranmıştır; derlemde böyle bir çift bulunmamıştır.

Yazarların metin uzunlukları çok farklıdır. Uzun eserlerin sonucu belirlemesini önlemek için değerlendirmede her yazardan
en çok 60 pasaj rastgele seçilmiş, seçimin tekrarlanabilmesi için sabit bir başlangıç değeri (2027) kullanılmıştır.

### 4. Üslup özellikleri

Her pasaj için 55 özellik hesaplanmıştır (Tablo 3). Sayımlar, pasaj uzunluğundan etkilenmemesi için 100 kelime başına
verilmiştir. Türkçe büyük-küçük harf kuralları (İ/i, I/ı) uygulanmış; baskıdan baskıya değişen düzeltme işareti (â, î, û)
kelime karşılaştırmalarında dikkate alınmamıştır. Tanımların tamamı Ek 2'dedir.

**Tablo 3.** Özellik grupları

| Grup | Sayı | Örnek |
|---|---:|---|
| Uzunluk | 3 | ortalama cümle uzunluğu, ortalama kelime uzunluğu, 10 ve daha çok harfli kelimeler |
| Söz varlığı zenginliği | 1 | 50 kelimelik kayan pencerede farklı kelime oranı |
| Noktalama | 8 | virgül, noktalı virgül, üç nokta |
| İşlev sözcükleri | 38 | ki, için, idi, ise, yani |
| Kelime kökeni | 2 | Arapça/Farsça kökenli kelimeler, diğer yabancı kökenli kelimeler |
| Ek ve tamlama örüntüleri | 3 | tireli izafet, Arapça/Farsça yapım kalıpları, -mekte/-makta |
| **Toplam** | **55** | |

**Kelime kökeni.** Köken bilgisi TDK Güncel Türkçe Sözlük'ten alınmıştır. Her eserin sık geçen kelimeleri, dönem etiketine
bakılmadan aday seçilmiş ve sözlükteki köken bilgisiyle 777 girdili bir liste kurulmuştur (397 Türkçe, 266 Arapça, 77 Farsça,
37 diğer) [DONDURMA]. Sözlükte bulunmayan kelimelerin kökeni bilinmiyor sayılmıştır; bu nedenle ölçülen oran, metindeki
gerçek yabancı kökenli kelime oranından düşüktür.

### 5. Modeller

- **Ana model:** lojistik regresyon. Her özelliğin her döneme katkısı katsayıyla görülebildiği için seçilmiştir. Özellikler
  standartlaştırılmış, dönemlere pasaj sayılarına göre dengeleyici ağırlık verilmiştir.
- **Karar ağacı:** aynı 55 özellikle, ikinci bir açıklanabilir model.
- **Karakter dizisi modeli:** 2–4 harflik dizilerin sıklığıyla çalışan lojistik regresyon. Hazır özellikler kullanmadan ne kadar
  başarı elde edilebildiğini gösterir.
- **Taban çizgileri:** her zaman eğitimde en çok bulunan dönemi söyleyen model ve rastgele tahminin beklenen başarısı.

### 6. Sınama: yazar dışarıda doğrulama

Aynı yazarın pasajları hem eğitimde hem sınamada bulunursa model dönemi değil yazarı tanıyabilir ve başarı olduğundan yüksek
görünür. Bunu önlemek için dokuz yazarın her biri sırayla tümüyle dışarıda bırakılmış, model diğer sekiz yazarla eğitilmiş ve
dışarıda kalan yazarın pasajları tahmin edilmiştir. Şu önlemler alınmıştır:

- Program, bir yazar veya eser iki tarafta birden bulunursa durur; bu denetim otomatik testle de sınanır.
- Standartlaştırma ve model ayarları yalnız eğitim yazarlarıyla, yine yazara göre gruplanmış üç katlı iç doğrulamayla belirlenmiştir.
- Köken listesi her adımda yalnız eğitim eserlerinden gelen kelimelerle yeniden kurulmuştur.

### 7. Başarı ölçüleri

Ana ölçü makro-F1'dir: her dönemin F1 değeri ayrı hesaplanıp ortalaması alınır, böylece üç dönem eşit ağırlık taşır.
Ayrıca doğruluk, yazar başına doğruluk ve karışıklık matrisi verilmiştir. Yazar düzeyinde, yazarın pasajlarına en çok
verilen dönem o yazarın tahmini sayılmıştır.

Aynı yazarın pasajları birbirine benzediği için %95 güven aralığı pasajlar değil **yazarlar** yeniden örneklenerek
hesaplanmıştır (dönem içinde yerine koyarak, 2.000 tekrar).

### 8. Baskı ve yazım etkisinin denetlenmesi

Derlemde dönem ile yayınevi iç içedir: Erken Cumhuriyet metinlerinin tümü aynı yayınevindendir, yapay zekâ çevrimyazılarının
tümü Servet-i Fünun dönemindendir. Modelin dönem yerine baskıyı öğrenme olasılığı üç yolla incelenmiştir:

1. **Özellik çıkarma.** Değerlendirme, noktalama özellikleri olmadan ve tireli izafet olmadan yinelenmiştir. Bunların yanı sıra
   ayrı veya bitişik yazılabilen *idi, imiş, ise, iken, ile* de çıkarılarak üçüncü bir değerlendirme yapılmıştır. Üçüncüsü baştan
   planlanmamış, iki baskının karşılaştırılmasından sonra eklenmiştir.
2. **Baskı tahmini.** Aynı özelliklerle dönem yerine metnin baskı grubu tahmin edilmiştir.
3. **Aynı metnin iki baskısı.** *Eylül* (Can ve TDK) ile *Araba Sevdası*'nın (Can ve Özgür) ortak sayfaları kelime kelime
   hizalanmış, baskı farkının özellikleri ve dönem tahminini ne kadar değiştirdiği ölçülmüştür.

### 9. Araçlar ve yapay zekâ kullanımı

Çözümleme Python 3.12 ve scikit-learn 1.9.1 ile yapılmıştır. Kod, özellik tanımları ve sonuç tabloları açık bir depodadır;
yayınevi baskılarının metinleri paylaşılmamıştır.

Yapay zekâ araçları (Claude) şu işlerde kullanılmıştır: program kodunun yazılması, Osmanlıca metinlerin çevrimyazısı ve
kontrolü, üç yazarın dönem etiketi önerisi, rapor taslağının hazırlanması. Dönem tahmini yapan model bir dil modeli değildir;
yukarıda tanımlanan özelliklerle bu çalışmada eğitilmiştir. **[ÖĞRENCİ: kendi yaptığınız işleri ve aldığınız kararları
buraya açıkça yazın: kaynak bulma, baskı seçimi, dönem kararları, denetim.]**

---

## İş-zaman çizelgesi [ÖĞRENCİ]

Gerçek tarihleri yazın. Depodaki kayıtlar 7 Aralık 2026'da başlıyor; daha önce yaptığınız okuma, konu seçimi ve kaynak taraması
varsa yalnız gerçekten yapıldığı aylara ekleyin.

| İş | Tarih (depo kayıtlarına göre) |
|---|---|
| Konu seçimi ve kaynak taraması | [ÖĞRENCİ] |
| Derlem altyapısı, yazar ve eser ölçütleri | 7–8 Aralık 2026 |
| Metinlerin toplanması, çevrimyazı ve kontrol | 7–20 Aralık 2026 |
| Özelliklerin tanımlanması ve programlanması | 8–11 Aralık 2026 |
| Değerlendirme ve baskı denetimleri | 8–22 Aralık 2026 (plan) |
| Raporun yazılması | 16 Aralık 2026 – 3 Ocak 2027 (plan) |

## Bulgular [DONDURMA]

Yorum yapmadan, numaralı tablo ve şekillerle. Sayıların tek kaynağı `reports/degerlendirme.md`. Plan:
- Tablo 4: modellerin makro-F1'i, güven aralığı, doğruluğu, yazar oylaması
- Şekil 1: karışıklık matrisi · Şekil 2: yazar başına doğruluk
- Şekil 3: en etkili özelliklerin katsayıları · Şekil 4: dönemlere göre 4–5 temel özelliğin dağılımı
- Tablo 5: özellik çıkarma sonuçları · Tablo 6: iki baskı karşılaştırması
- Baskı tahmini sonucu (uyarı niteliğinde; gizlenmeyecek)

## Sonuç ve tartışma [ÖĞRENCİ]

Mutlaka yer alacak sınırlılıklar:
- Yazar sayısı az (dönem başına üç), bu yüzden güven aralığı geniş. Ahmet Mithat 13, Safvet Ziya 20 pasajla temsil ediliyor.
- Dönem ile baskı iç içe; baskı tahmini deneyi bu etkiyi dışlayamadığımızı gösteriyor.
- Çevrimyazı metinlerin üçünde hata oranı %1 sınırının üzerinde.
- Mehmet Rauf ve Recaizade yanlış tahmin edildi (ikisi de Erken Cumhuriyet). Edebî açıklaması tartışılmalı; kesin neden gibi yazılmamalı.

## Öneriler [ÖĞRENCİ]

## Kaynaklar (APA) [ÖĞRENCİ]

Eserlerin künyeleri `data/works.csv`'de. Ayrıca gerekenler: TDK Güncel Türkçe Sözlük, TDV İslâm Ansiklopedisi maddeleri,
5846 sayılı Kanun, servetifunundergisi.com, scikit-learn, Giriş'teki araştırmalar.

## Ekler

Ayrı PDF olarak EK BELGELER'e yüklenir (dosya adı en fazla 25 karakter, en çok 10 MB, kişisel bilgi yok):
- Ek 1. Derlem künyesi ve dışlanan eserler (`Ek1_Derlem.pdf`)
- Ek 2. Özellik tanımları (`Ek2_Ozellikler.pdf`)
- Ek 3. Ayrıntılı sonuçlar ve çevrimyazı kontrolleri (`Ek3_Sonuclar.pdf`)
