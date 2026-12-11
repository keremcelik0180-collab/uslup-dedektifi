# Özellik tanımları — Python ve TypeScript ortak spesifikasyonu (sürüm 2)

Terimler `metin_kurallari.md`'dedir. `W` = `words(metin)`, `N = |W|`, `S = sentences(metin)`.
`anahtar(w) = strip_circumflex(tr_lower(w))`. "100 kelimede" = `100 × sayı / N` (N = 0 ise 0).
Özellik sırası `shared/features.json`'dadır; `işlev` girdisi `islev_sozcukleri.json`'daki sözcüklerle
aynı sırada açılır.

## Uzunluk
- `cumle_uzunlugu` = Σ_{s∈S} |words(s)| / |S|. (Cümle sınırları dışında kalan kelime olmaz.)
- `kelime_uzunlugu` = Σ letter_count(w) / N.
- `uzun_kelime` = 100 kelimede `letter_count(w) ≥ 10` olan kelime sayısı.

## Söz varlığı
- `mattr`: dizi = [anahtar(w) for w in W], pencere L = 50.
  N = 0 → 0; N < L → |küme(dizi)| / N; aksi hâlde ortalama_{i=0..N−L} |küme(dizi[i:i+L])| / L.

## Noktalama (karakter sayımı, 100 kelimede)
`p_virgul` `,` · `p_noktali_virgul` `;` · `p_iki_nokta` `:` · `p_uc_nokta` `…` · `p_unlem` `!` ·
`p_soru` `?` · `p_tire` `—` · `p_tirnak` `"`.
Not: `19.00`'daki nokta ya da `S.3`'teki iki nokta da sayılır; normalize edilmiş metinde `...` zaten `…`'dir.

## İşlev sözcükleri
Her `fw_*` için: 100 kelimede, `anahtar(w)` listedeki biçimlerden birine **tam eşit** olan kelime sayısı.

## Köken (sözlük: `shared/lexicons/koken.json`, `girdiler`: anahtar → türkçe | arapça | farsça | diğer)
Bir kelimenin kökeni `köken(w)`:
1. `k = anahtar(w)`; `k` içinde `'` varsa ilk `'`'ten öncesi, `-` varsa ilk `-`'den öncesi alınır
   (`istanbul'a` → `istanbul`, `erbab-ı` → `erbab`).
2. `k` sözlükteyse onun kökeni.
3. Değilse **gövde arama**: sözlükteki her `e` için, `len(e) ≥ 4`, `k` `e` ile başlıyor ve
   `len(k) − len(e) ≤ 6` ise aday. Ayrıca `e` sert ünsüzle bitiyorsa (`p ç t k`) yumuşamış biçimi
   (`b c d ğ`) de aynı koşulla aday olur (`kalp` → `kalbi`). En uzun aday seçilir; eşitlikte önce
   asıl yazılış, sonra alfabetik ilk.
4. Aday yoksa köken bilinmiyor.

- `koken_ar_fa` = 100 kelimede, **işlev sözcüğü olmayan** ve kökeni `arapça` ya da `farsça` olan kelime sayısı.
- `koken_diger` = aynı koşulla kökeni `diğer` olan kelime sayısı.
"İşlev sözcüğü" = `islev_sozcukleri.json`'daki herhangi bir biçim (ör. `ve`, `ki`, `fakat` köken
sayımına girmez; bunlar ayrı özelliklerdir).

## Ek örüntüleri (anahtar üzerinde, 100 kelimede)
- `ek_izafet`: kelime `-` içeriyor ve son `-`'den sonraki parça `ı i u ü yı yi yu yü` değerlerinden biri.
- `ek_arapca_kalip`: `len(k) ≥ 6` ve `k`, `(iyyet|iyet|iyat|ıyat|hane|perver|engiz|zade)` ardından
  en çok 5 harf ile bitiyor (düzenli ifade `(iyyet|iyet|iyat|ıyat|hane|perver|engiz|zade)\p{L}{0,5}$`).
  Önce `-` varsa son parçaya değil **tüm anahtara** bakılır.
- `ek_mekte`: `k` içinde `mekte`, `makta`, `mekde` ya da `makda` geçiyor ve hemen ardından `p` ya da `b`
  gelmiyor (`mektep`, `mektebe` sayılmaz). `mekde`/`makda`: eski imlalı çevrimyazılar (`olmakda`);
  sürüm 2'de eklendi (2026-12-11), sonuçlara bakılmadan, yazım farkı özelliği bozmasın diye.
