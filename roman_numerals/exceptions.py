"""Roma sayısı çeviricisinin özel hataları."""


class InvalidRomanNumeralError(ValueError):
    """Geçersiz veya kanonik olmayan bir Roma sayısı girildiğinde fırlatılır."""
