"""Roman rakam çeviricisinin story testleri."""

import pytest

from roman_numerals import convert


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
