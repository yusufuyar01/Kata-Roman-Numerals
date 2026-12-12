# Roman Numerals

Çocuğun okul ödevindeki Roma rakamlarını kontrol etmek için Roma sayısını tam sayıya çevirir.

```python
from roman_numerals import convert

convert("MCMXCIV")  # 1994
```

`convert(roman: str) -> int` 1 ile 4999 arasında bir tam sayı döndürür. `to_roman(number: int) -> str` bunun tersini, kanonik yazımı üretir.

## Kararlar

- Küçük harf kabul edilir: `xiv` ile `XIV` aynıdır.
- Baştaki ve sondaki boşluk silinir. İçerideki boşluk kabul edilmez.
- Geçerli aralık **1–4999**. Müşteri isteğiyle standart 3999 tavanı kullanılmaz. Bu yüzden `MMMM` = 4000 geçerlidir; `MMMMM` geçersizdir.
- `M` art arda en fazla 4 kez gelebilir. `I`, `X` ve `C` art arda en fazla 3 kez. `V`, `L` ve `D` tekrar edemez. Sayılan toplam sembol değil, art arda dizidir: `MMMMCM` = 4900 geçerlidir.
- Kanonik biçimin tanımı şudur: `^M{0,4}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$`
- Çalışan doğrulama bu regex'i çalıştırmaz. Sayıyı okur, `to_roman` ile kanonik yazımı üretir ve girdiyle karşılaştırır. Eşit değilse hata, doğru yazımı da söyler.
- Story 2 metnindeki "XII = 13" yazım hatasıdır. Doğru eşleme `XII` = 12, `XIII` = 13.
- Story 4 metnindeki "MCMXCVII = 1998" yazım hatasıdır. `MCMXCVII` = 1997, `MCMXCVIII` = 1998.

## Kurulum

Python 3.10 veya üzeri gerekir. Çalışma zamanı bağımlılığı yoktur.

```bash
pip install -r requirements-dev.txt
```

## Testler

Proje kökünden:

```bash
pytest
```

## Komut satırı

```bash
python -m roman_numerals MCMXCIV
```

Stdout'a `1994` yazar ve 0 ile çıkar.

Hatalı girdi programı çökertmez. Mesaj stderr'e `Hata:` ile yazılır ve çıkış kodu 1 olur:

```bash
python -m roman_numerals IIII
```

```text
Hata: Geçersiz Roma sayısı: 'IIII'. Kanonik biçim 'IV'.
```

Argüman verilmezse her satırda bir Roma sayısı ister. `q` (büyük veya küçük harf, kenar boşluklu) ile 0 döner. Hatalı satırda mesaj basılır ve döngü sürer. Girdi kapanırsa da 0 ile çıkar. Birden fazla argüman kullanım hatasıdır ve 1 döner.

## Story durumu

- [x] 1. Tek haneli Roma sayıları: I=1, V=5, X=10, L=50, C=100, D=500, M=1000
- [x] 2. Toplamalı Roma sayıları
- [x] 3. Çıkarmalı Roma sayıları: IV=4, IX=9, XL=40, XC=90, CD=400, CM=900
- [x] 4. Toplamalı ve çıkarmalı bir arada
- [x] 5. Geçersiz girdiler `InvalidRomanNumeralError` fırlatır

## Geçersiz girdi

`convert` geçersiz girdide `InvalidRomanNumeralError` fırlatır. Bu `ValueError` alt sınıfıdır. Çıplak `KeyError` veya `TypeError` beklenmez.

| Durum | Mesaj |
| --- | --- |
| Metin değil (`None`, sayı, liste) | `Roma sayısı metin olmalıdır, {tip} verildi.` |
| Boş veya yalnızca boşluk | `Roma sayısı boş olamaz.` |
| `I V X L C D M` dışında karakter | `Geçersiz karakter içeriyor: '{girdi}'. Yalnızca I, V, X, L, C, D ve M kullanılır.` |
| 1–4999 dışı, örneğin `MMMMM` | `Roma sayısı 1 ile 4999 arasında olmalıdır.` |
| Kanonik değil, örneğin `IIII`, `VV`, `IL`, `IIV` | `Geçersiz Roma sayısı: '{girdi}'. Kanonik biçim '{kanonik}'.` |

Yasal çıkarma çiftleri yalnız `IV`, `IX`, `XL`, `XC`, `CD` ve `CM` dir. `to_roman` başka çıkarma çifti üretmez.
