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
    """Büyükten küçüğe dizilmiş Roma sembollerini toplayarak tam sayıya çevirir.

    Tek sembol de geçerlidir: I, V, X, L, C, D ve M.

    Args:
        roman: Azalan sırada Roma sembolleri.

    Returns:
        Sembollerin toplamı.
    """
    return sum(_SYMBOL_VALUES[symbol] for symbol in roman)
