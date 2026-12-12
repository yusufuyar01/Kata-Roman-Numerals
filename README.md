# Roman Numerals

Çocuğun okul ödevindeki Roma rakamlarını kontrol etmek için Roma sayısını tam sayıya çevirir.

Ana fonksiyon: `convert(roman: str) -> int`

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

## Story durumu

- [x] 1. Tek haneli Roma sayıları: I=1, V=5, X=10, L=50, C=100, D=500, M=1000
- [x] 2. Toplamalı Roma sayıları. Story metnindeki "XII = 13" yazım hatasıdır; doğru eşleme `XII` = 12, `XIII` = 13.
- [x] 3. Çıkarmalı Roma sayıları: IV=4, IX=9, XL=40, XC=90, CD=400, CM=900
- [x] 4. Toplamalı ve çıkarmalı bir arada. Story metnindeki "MCMXCVII = 1998" yazım hatasıdır; `MCMXCVII` = 1997, `MCMXCVIII` = 1998.
- [ ] 5. Geçersiz girdiler

Komut satırı arayüzü ve ayrıntılı geçersiz girdi kuralları ilgili adımlar bitince eklenecek.
