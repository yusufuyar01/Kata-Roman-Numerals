"""Roma rakamlarını tam sayıya çevirir."""

from roman_numerals.exceptions import InvalidRomanNumeralError

_SYMBOL_VALUES: dict[str, int] = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}

_CANONICAL_PAIRS: tuple[tuple[int, str], ...] = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)

_MIN_VALUE = 1
_MAX_VALUE = 4999
_RANGE_ERROR = "Roma sayısı 1 ile 4999 arasında olmalıdır."


def convert(roman: str) -> int:
    """Roma rakamını 1 ile 4999 arasında bir tam sayıya çevirir.

    Girdi baştaki ve sondaki boşluklardan arındırılır, sonra büyük harfe
    çevrilir. Sembol kendinden sonrakinden küçükse çıkarılır, değilse eklenir.
    Sonuç tekrar kanonik Roma yazımına çevrilip girdiyle aynı değilse sayı
    geçersizdir.

    Args:
        roman: Roma sayısı.

    Returns:
        Karşılık gelen tam sayı.

    Raises:
        InvalidRomanNumeralError: Girdi metin değilse, boşsa, geçersiz karakter
            içeriyorsa, 1 ile 4999 dışındaysa veya kanonik değilse.
    """
    normalized = _normalize(roman)
    value = _parse(normalized)
    if not _MIN_VALUE <= value <= _MAX_VALUE:
        raise InvalidRomanNumeralError(_RANGE_ERROR)
    canonical = to_roman(value)
    if canonical != normalized:
        raise InvalidRomanNumeralError(
            f"Geçersiz Roma sayısı: '{normalized}'. Kanonik biçim '{canonical}'."
        )
    return value


def to_roman(number: int) -> str:
    """Tam sayının kanonik Roma yazımını üretir.

    4000 ile 4999 arasındaki sayılar dört M ile başlar.

    Args:
        number: 1 ile 4999 arasında bir tam sayı.

    Returns:
        Kanonik Roma sayısı.

    Raises:
        InvalidRomanNumeralError: Sayı 1 ile 4999 arasında değilse.
    """
    if (
        isinstance(number, bool)
        or not isinstance(number, int)
        or not _MIN_VALUE <= number <= _MAX_VALUE
    ):
        raise InvalidRomanNumeralError(_RANGE_ERROR)
    remaining = number
    parts: list[str] = []
    for value, symbol in _CANONICAL_PAIRS:
        count, remaining = divmod(remaining, value)
        parts.append(symbol * count)
    return "".join(parts)


def _normalize(roman: str) -> str:
    """Girdiyi kanonik karşılaştırmaya hazırlar."""
    if not isinstance(roman, str):
        received = type(roman).__name__
        raise InvalidRomanNumeralError(
            f"Roma sayısı metin olmalıdır, {received} verildi."
        )
    normalized = roman.strip().upper()
    if not normalized:
        raise InvalidRomanNumeralError("Roma sayısı boş olamaz.")
    if any(symbol not in _SYMBOL_VALUES for symbol in normalized):
        raise InvalidRomanNumeralError(
            f"Geçersiz karakter içeriyor: '{normalized}'. "
            "Yalnızca I, V, X, L, C, D ve M kullanılır."
        )
    return normalized


def _parse(roman: str) -> int:
    """Normalize edilmiş Roma sayısını soldan sağa tarar."""
    total = 0
    last_index = len(roman) - 1
    for index, symbol in enumerate(roman):
        value = _SYMBOL_VALUES[symbol]
        if index < last_index and value < _SYMBOL_VALUES[roman[index + 1]]:
            total -= value
        else:
            total += value
    return total
