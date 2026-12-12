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
    """Tek bir Roma sembolünü tam sayıya çevirir.

    Şu an yalnızca I, V, X, L, C, D ve M desteklenir.

    Args:
        roman: Tek karakterlik Roma sembolü.

    Returns:
        Sembolün tam sayı değeri.
    """
    return _SYMBOL_VALUES[roman]
