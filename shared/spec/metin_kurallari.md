# Metin kuralları — Python ve TypeScript ortak spesifikasyonu (sürüm 1)

Bu belge özelliklerin hesaplandığı metin işlemlerini tanımlar. `analysis/src/uslup/text.py` ve
`web/src/lib/text.ts` **bu belgeyi** uygular; ikisi `shared/fixtures/` üzerinde aynı sonucu vermelidir.
Girdi her zaman `normalize_text` çıktısıdır (NFC, tırnak/tire/üç nokta birleşik, paragraflar `\n\n` ile ayrık).

## 1. Harf
Harf = Unicode genel kategorisi `L` ile başlayan karakter (Lu, Ll, Lt, Lm, Lo).
- Python: `unicodedata.category(c).startswith("L")`
- TypeScript: `/\p{L}/u`

Rakam, alt çizgi, birleştirici işaretler harf **değildir** (NFC sonrası Türkçe metinde birleştirici işaret kalmaz).

## 2. Küçük harfe çevirme (`tr_lower`)
1. `I` → `ı`, `İ` → `i` (Türkçe kuralı; önce bu yapılır).
2. Sonra her karakter tek tek dilin standart küçültmesiyle küçültülür; sonucu tek karakter değilse
   karakter **olduğu gibi** bırakılır.

Python `str.lower()` doğrudan kullanılmaz: `"İ".lower()` iki karakter (`i̇`) verir, `"I".lower()` → `i` olur.

## 3. Şapka kaldırma (`strip_circumflex`)
`â→a, î→i, û→u, Â→A, Î→I, Û→U`. Köken sözlüğü eşleştirmesi ve işlev sözcüğü sayımı şapkasız biçimde
yapılır; böylece baskının şapka tercihi (edisyon farkı, Risk R2) sonucu etkilemez.

## 4. Kelime (`words`)
Kelime = bir ya da daha çok harf; içinde, iki yanı harf olan tek bir `'` (kesme) ya da `-` (tire) bulunabilir.

    kelime := harf+ ( ("'" | "-") harf+ )*

- `İstanbul'a` → 1 kelime; `ziya-yı` → 1 kelime; `1908-1918` → 0 kelime; `Bey'in,` → `Bey'in`.
- `—` (uzun tire) ve `…` kelime ayırır.
- Rakamlar kelime değildir ve kelimeyi böler: `a1b` → `a`, `b`.

## 5. Kelime uzunluğu
Kelimedeki **harf** sayısı; `'` ve `-` sayılmaz (`İstanbul'a` = 9).

## 6. Cümle (`sentences`)
Metin, cümle sonu işaretlerinden sonra bölünür:
- Cümle sonu: bir ya da daha çok `.`, `!`, `?`, `…` karakterinden oluşan dizi; hemen ardından gelen
  `"` `'` `)` karakterleri de cümleye dahildir.
- Bölme yalnız dizinin ardından **boşluk ya da metin sonu** geliyorsa yapılır (`19.00`, `S.3` bölünmez).
- Kısaltma istisnası: `.` ile biten dizi, öncesindeki kelime `KISALTMALAR` listesindeyse bölmez
  (`Dr. Ali` tek cümle). Liste: `Dr, Prof, Doç, Av, Yrd, Bkz, bkz, vs, vb, No, s, S, M, Mme, Mlle, Mr`.
- Paragraf sınırı (`\n\n`) her zaman cümleyi bitirir.
- İçinde hiç kelime olmayan parçalar cümle sayılmaz (`…`, `—`).

## 7. Sayımlar
- Noktalama sayımları karakter düzeyindedir: `…` bir karakterdir ve bir üç nokta sayılır; `?!` hem bir soru
  hem bir ünlem sayılır. Tırnak sayımı `"` karakteri sayısıdır.
- Oranlar **100 kelime başına** verilir: `100 × sayı / kelime_sayısı`. Kelime yoksa 0.
- Ortalama değerler: tanımsızsa (bölen 0) 0.
