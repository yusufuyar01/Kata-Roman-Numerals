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
