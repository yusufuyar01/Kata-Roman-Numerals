"""Roma rakamlarını tam sayıya çevirir."""

_SYMBOL_VALUES: dict[str, int] = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def convert(roman: str) -> int:
    """Roma rakamını soldan sağa tarayarak tam sayıya çevirir.

    Sembol kendinden sonrakinden küçükse çıkarılır, değilse eklenir.
    Böylece IV, IX, XL, XC, CD ve CM çıkarma çiftleri de çözülür.

    Args:
        roman: Roma sayısı.

    Returns:
        Karşılık gelen tam sayı.
    """
    total = 0
    last_index = len(roman) - 1
    for index, symbol in enumerate(roman):
        value = _SYMBOL_VALUES[symbol]
        if index < last_index and value < _SYMBOL_VALUES[roman[index + 1]]:
            total -= value
        else:
            total += value
    return total
