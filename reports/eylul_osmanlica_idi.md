# Eylül: Osmanlıca ilk yayında "idi" ayrı mı, bitişik mi? (9 Ara 2026)

**Soru.** Eylül TDK 2024 baskısında ayrı yazılmış "idi" çok az (68.728 kelimede 17; bitişik yaklaşık 2.500).
YZ çevrimyazılarında ve Araba Sevdası (Özgür) baskısında bu oran yaklaşık 1:1. TDK baskısı ayrı "idi"leri
birleştirmiş olabilir mi, yoksa Mehmet Rauf zaten bitişik mi yazıyordu?

**Kaynak.** Kullanıcının taraması `eylül.pdf`: *Servet-i Fünun* dergisindeki tefrika (1900, 86 PDF sayfası,
yalnız görüntü, metin katmanı yok). Dosya yerel, depoda yok.

**Yöntem.** Sayfalar tohumla seçildi: `random.Random(20261208).sample(range(1, 86), 5)` → PDF s. 5, 22, 47, 66, 69.
Her sayfadan bir sütun 170 dpi'da üç parçaya kırpıldı ve elle okundu. Sayılan biçimler şunlar:
- Ayrı yazılan ایدی.
- Bitişik ek-fiil hikâyesi: -یوردی, -ردی, -مشدی, -سه‌یدی ve isim + دی (ör. واردی, یوقدی).

Basit geçmiş zaman fiilleri (ör. ایتدی "etti", باشلادی "başladı") sayılmadı.
PDF s. 69'da rastgele düşen sütun Eylül değil, aynı sayıdaki (515) başka bir tefrikanın sonuydu
("طقوزنجی باب … مابعدی وار"). Bu yüzden o sayfada Eylül'ün devam ettiği sütun okundu, öteki sütun ayrıca not edildi.
Sayım elle yapıldı, küçük sapmalar olabilir; sonuç yaklaşıktır.

## Sonuç

| Metin | bitişik | ayrı ایدی | ayrı payı |
|---|---|---|---|
| Eylül, Servet-i Fünun tefrikası (5 sayfa, 8 parça) | ~51 | 2 | ~%4 |
| Eylül, TDK 2024 (tam metin, otomatik sayım) | ~2.500 | 17 | ~%0,7 |
| Aynı sayıdaki başka tefrika (s. 69, tek sütun parçası) | az | 4 | — |

Orijinaldeki iki ayrı "idi" TDK baskısında bulundu. **İkisi de birleştirilmiş:**

| Tefrika (1900) | TDK 2024 |
|---|---|
| نجیبك صمیمیت و جدیتی ایدی ("ciddiyeti idi") | "Necip'in samimiyet ve ciddiyetiydi" |
| دوام ایده‌بیله‌جکمی ایدی ؟ ("edebilecek mi idi?") | "devam edebilecek miydi?" |

## Yorum

1. **Mehmet Rauf (ya da derginin dizgisi) "idi"yi zaten büyük ölçüde bitişik yazıyor.** Ayrı yazım payı yalnız ~%4.
   TDK'daki düşük oranın asıl nedeni yazarın kendi yazımı, baskının müdahalesi değil.
2. **Yine de TDK baskısı kalan ayrı "idi"leri birleştiriyor.** Örneklemdeki 2 vakanın ikisi de birleşmiş.
   TDK künyesindeki "müdahalesiz" ifadesi yazım düzeyinde tam doğru değil. Ayrı yazım payı ~%4'ten ~%0,7'ye düşüyor.
3. Aynı dergi sayısındaki başka bir yazar "idi"yi ayrı yazıyor ("ایتمش ایدی", "کیرر ایدی", "باقیور ایدی",
   "عبارت ایدی"). Bu, bitişik yazımın derginin genel dizgi kuralı olmadığını, yazara özgü olduğunu düşündürüyor.
4. **Model için anlamı.** `fw_idi` özelliğinde Eylül'ün değeri baskı yüzünden biraz düşük. Ama orijinal de düşük
   olduğundan Mehmet Rauf'un Erken Cumhuriyet'e kaymasının ana nedeni büyük olasılıkla bu değil. Bu, baskıya duyarsız
   modelde de yanlışlığın sürmesiyle (%32) tutarlı.
5. YZ çevrimyazılarındaki yüksek ayrı "idi" payının taramaya sadık olduğu doğrulandı (aşağıda).

## Ek kontrol: YZ çevrimyazıları "idi"yi taramadaki gibi mi yazıyor? (9 Ara)

**Soru.** Çevrimyazılarda ayrı "idi" payı yüksek: Mai ve Siyah 1/2/3'te 234/205/207 ayrı "idi" var, bitişik ek-fiil
biçimleri yaklaşık 305/448/599. Salon Köşelerinde'de 15 ayrı, ~43 bitişik. Bu, Eylül tefrikasındaki ~%4'ten çok
yüksek. Çevrimyazıyı yapan YZ "idi"yi ayırıyor olabilir mi?

**Yöntem.**
- Tohum `random.Random(20261209)` ile her Mai ve Siyah çevrimyazısından 3 ayrı "idi" örneği seçildi. Üçü
  (kitap s. 109, 188–189, 338) taramada arandı.
- Ayrıca taramadan 3 sayfa çifti satır satır çevrimyazıyla eşleştirildi: s. 144–145, 194–195, 188–189.
- Salon Köşelerinde'nin ilk sayfası (dergi s. 334) da tarandı.

**Sonuç.** Bakılan 15 ek-fiil vakasının hepsinde çevrimyazı taramayla aynı biçimde yazılmış. Ayrı yazılmışlar
yine ayrı, bitişik yazılmışlar yine bitişik:

| Tarama | Çevrimyazı |
|---|---|
| بو محاوره آرتق قرین خاتمه اولمش ایدی (s. 109) | "karîn-i hâtime olmuş idi" |
| تصور ایتمش ایدی · بوش ایدی · بی‌تکلف ایدی (s. 188–189) | "tasavvur etmiş idi" · "boş idi" · "bî-teklîf idi" |
| کورمه‌مشدی · ایستردی (s. 188–189) | "görmemişdi" · "isterdi" (bitişik) |
| حدت ایتمش ایدی‌که (s. 338) | "hiddet etmiş idi ki" |
| آتیله‌یوره‌جك کبی ایدی · کچیورلردی (s. 144) | "atılıverecek gibi idi" · "geçiyorlardı" |
| مشغول ایکن · ایدیوردی (s. 194) | "meşgûl iken" · "ediyordu" |
| کونی ایدی · طرفندن ایدی · یازیلی ایدی (Salon, s. 334) | "günü idi" · "tarafından idi" · "yazılı idi" |

Taranan sayfalarda Halit Ziya ve Safvet Ziya "idi"yi gerçekten sık sık ayrı yazıyor; en çok "-mış idi" kalıbında ve
isimden sonra.

**Yorum.**
- Çevrimyazılar bu açıdan güvenilir. Yüksek ayrı "idi" payı yazarların kendi yazımı, YZ'nin yarattığı bir iz değil.
- Mehmet Rauf ise aynı dergide, aynı yıllarda "idi"yi neredeyse hep bitişik yazıyor. Yani `fw_idi`'deki
  Rauf ↔ Halit Ziya/Safvet Ziya farkı büyük ölçüde gerçek bir üslup farkı, baskı izi değil. Rauf'un Erken
  Cumhuriyet'e kaymasının bir nedeni bu özgün bitişik yazım olabilir (yorumdur, ayrıca sınanmadı).
- Edisyon tahmininde "dönem artığı 1,000" uyarısı yine de duruyor. Ama en azından "idi" özelliği için bu sonuç
  baskıdan değil yazardan geliyor gibi görünüyor.

Sınırlılık: Eylül örneklemi küçük (5 sayfa, 2 ayrı vaka); çevrimyazı kontrolü 15 vaka (Mai ve Siyah 11, Salon 3, ayrıca "salıyorlardı"). Sonuçlar yön gösterir, kesin oran vermez.
