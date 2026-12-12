"""Roman rakam çeviricisinin story testleri."""

import pytest

from roman_numerals import InvalidRomanNumeralError, convert, to_roman


class TestStory1SingleDigit:
    """Tek haneli Roma sembollerini çevirir."""

    @pytest.mark.parametrize(
        ("roman", "expected"),
        [
            ("I", 1),
            ("V", 5),
            ("X", 10),
            ("L", 50),
            ("C", 100),
            ("D", 500),
            ("M", 1000),
        ],
    )
    def test_customer_examples(self, roman: str, expected: int) -> None:
        assert convert(roman) == expected


class TestStory2Additive:
    """Büyükten küçüğe dizilmiş sembolleri toplar."""

    @pytest.mark.parametrize(
        ("roman", "expected"),
        [
            ("II", 2),
            ("III", 3),
            ("VI", 6),
            ("VII", 7),
            ("XI", 11),
            ("XII", 12),
            ("XIII", 13),
            ("LX", 60),
        ],
    )
    def test_customer_examples(self, roman: str, expected: int) -> None:
        assert convert(roman) == expected

    @pytest.mark.parametrize(
        ("roman", "expected"),
        [
            ("XV", 15),
            ("LXX", 70),
            ("MDC", 1600),
        ],
    )
    def test_acceptance_examples(self, roman: str, expected: int) -> None:
        assert convert(roman) == expected

    @pytest.mark.parametrize(
        ("roman", "expected"),
        [
            ("XX", 20),
            ("XXX", 30),
            ("CCC", 300),
            ("MMM", 3000),
            ("MMMM", 4000),
            ("MMMMD", 4500),
            ("VIII", 8),
            ("MDCLXVI", 1666),
        ],
    )
    def test_extra_examples(self, roman: str, expected: int) -> None:
        assert convert(roman) == expected


class TestStory3Subtractive:
    """Küçük sembol büyük sembolden önce gelince çıkarır."""

    @pytest.mark.parametrize(
        ("roman", "expected"),
        [
            ("IV", 4),
            ("IX", 9),
            ("XL", 40),
            ("XC", 90),
        ],
    )
    def test_customer_examples(self, roman: str, expected: int) -> None:
        assert convert(roman) == expected

    @pytest.mark.parametrize(
        ("roman", "expected"),
        [
            ("CD", 400),
            ("CM", 900),
        ],
    )
    def test_other_legal_pairs(self, roman: str, expected: int) -> None:
        assert convert(roman) == expected


class TestStory4Combined:
    """Toplamalı ve çıkarmalı yazımları birlikte çözer."""

    @pytest.mark.parametrize(
        ("roman", "expected"),
        [
            ("XLVI", 46),
            ("XCVIII", 98),
            ("CDXLVI", 446),
            ("MCMXCVII", 1997),
            ("MCMXCVIII", 1998),
        ],
    )
    def test_customer_examples(self, roman: str, expected: int) -> None:
        assert convert(roman) == expected

    @pytest.mark.parametrize(
        ("roman", "expected"),
        [
            ("XIV", 14),
            ("XLII", 42),
            ("XCIX", 99),
            ("MCMXCIV", 1994),
            ("MMXXIV", 2024),
            ("MMMCMXCIX", 3999),
        ],
    )
    def test_acceptance_examples(self, roman: str, expected: int) -> None:
        assert convert(roman) == expected

    @pytest.mark.parametrize(
        ("roman", "expected"),
        [
            ("MMMMCMXCIX", 4999),
        ],
    )
    def test_upper_bound(self, roman: str, expected: int) -> None:
        assert convert(roman) == expected

    @pytest.mark.parametrize(
        ("roman", "expected"),
        [
            ("XLIX", 49),
            ("CDXLIV", 444),
            ("MCMXCIX", 1999),
        ],
    )
    def test_extra_examples(self, roman: str, expected: int) -> None:
        assert convert(roman) == expected


class TestToRoman:
    """Tam sayıdan kanonik Roma yazımı üretir."""

    @pytest.mark.parametrize(
        ("number", "expected"),
        [
            (1, "I"),
            (4, "IV"),
            (9, "IX"),
            (40, "XL"),
            (90, "XC"),
            (400, "CD"),
            (444, "CDXLIV"),
            (900, "CM"),
            (1994, "MCMXCIV"),
            (2024, "MMXXIV"),
            (3999, "MMMCMXCIX"),
            (4000, "MMMM"),
            (4500, "MMMMD"),
            (4999, "MMMMCMXCIX"),
        ],
    )
    def test_canonical_forms(self, number: int, expected: str) -> None:
        assert to_roman(number) == expected

    @pytest.mark.parametrize("number", [0, 5000])
    def test_out_of_range(self, number: int) -> None:
        with pytest.raises(InvalidRomanNumeralError, match="1 ile 4999"):
            to_roman(number)


class TestStory5Invalid:
    """Geçersiz girdide anlaşılır bir hata fırlatır."""

    @pytest.mark.parametrize(
        "roman",
        [
            "A",
            "B",
            "E",
            "F",
            "G",
            "H",
            "J",
            "K",
            "N",
            "O",
            "P",
            "Q",
            "R",
            "S",
            "T",
            "U",
            "W",
            "Y",
            "Z",
            "a",
            "b",
            "e",
            "f",
            "g",
            "h",
            "ABC",
            "X1",
            "IIII5",
            "X I",
        ],
    )
    def test_invalid_characters(self, roman: str) -> None:
        with pytest.raises(
            InvalidRomanNumeralError,
            match="Yalnızca I, V, X, L, C, D ve M",
        ):
            convert(roman)

    @pytest.mark.parametrize("roman", ["", " ", "   ", "\n", "\t"])
    def test_blank_input(self, roman: str) -> None:
        with pytest.raises(InvalidRomanNumeralError, match="boş olamaz"):
            convert(roman)

    @pytest.mark.parametrize(
        ("value", "type_name"),
        [
            (None, "NoneType"),
            (14, "int"),
            (3.14, "float"),
            (["X"], "list"),
        ],
    )
    def test_non_string(self, value: object, type_name: str) -> None:
        with pytest.raises(
            InvalidRomanNumeralError,
            match=f"metin olmalıdır, {type_name} verildi",
        ):
            convert(value)  # type: ignore[arg-type]

    @pytest.mark.parametrize(
        ("roman", "canonical"),
        [
            ("IIII", "IV"),
            ("VIIII", "IX"),
            ("XXXX", "XL"),
            ("CCCC", "CD"),
            ("VV", "X"),
            ("LL", "C"),
            ("DD", "M"),
            ("IL", "XLIX"),
            ("IC", "XCIX"),
            ("ID", "CDXCIX"),
            ("IM", "CMXCIX"),
            ("XD", "CDXC"),
            ("XM", "CMXC"),
            ("VX", "V"),
            ("LC", "L"),
            ("DM", "D"),
            ("IIV", "V"),
            ("IXIX", "XVIII"),
            ("XCX", "C"),
            ("IVI", "V"),
        ],
    )
    def test_non_canonical(self, roman: str, canonical: str) -> None:
        with pytest.raises(
            InvalidRomanNumeralError,
            match=f"Kanonik biçim '{canonical}'",
        ):
            convert(roman)

    def test_five_thousands_are_out_of_range(self) -> None:
        with pytest.raises(InvalidRomanNumeralError, match="1 ile 4999"):
            convert("MMMMM")

    @pytest.mark.parametrize(
        ("roman", "expected"),
        [
            ("xiv", 14),
            ("Xiv", 14),
            ("  XIV  ", 14),
            (" mmxxiv ", 2024),
            ("I", 1),
            ("MMMM", 4000),
            ("MMMMD", 4500),
            ("MMMCMXCIX", 3999),
            ("MMMMCMXCIX", 4999),
        ],
    )
    def test_accepted_forms(self, roman: str, expected: int) -> None:
        assert convert(roman) == expected


class TestRoundTripAll:
    """1 ile 4999 arasındaki her değer kendi Roma yazımına dönmelidir."""

    def test_every_value_round_trips(self) -> None:
        for number in range(1, 5000):
            roman = to_roman(number)
            assert convert(roman) == number, f"{number} -> {roman}"
