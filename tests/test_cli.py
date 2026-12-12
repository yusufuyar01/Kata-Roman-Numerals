"""Komut satırı arayüzünün testleri."""

from io import StringIO

import pytest

from roman_numerals.cli import main


def test_argument_prints_value() -> None:
    stdout, stderr = StringIO(), StringIO()
    code = main(["MCMXCIV"], stdout=stdout, stderr=stderr)
    assert code == 0
    assert stdout.getvalue() == "1994\n"
    assert "Traceback" not in stderr.getvalue()


def test_invalid_argument_exits_with_message() -> None:
    stdout, stderr = StringIO(), StringIO()
    code = main(["IIII"], stdout=stdout, stderr=stderr)
    assert code == 1
    assert stdout.getvalue() == ""
    assert stderr.getvalue().startswith("Hata:")
    assert "Traceback" not in stderr.getvalue()


@pytest.mark.parametrize("roman", ["A", "B", "E", "F", "G", "H"])
def test_non_roman_letter_does_not_crash(roman: str) -> None:
    stdout, stderr = StringIO(), StringIO()
    code = main([roman], stdout=stdout, stderr=stderr)
    combined = stdout.getvalue() + stderr.getvalue()
    assert code == 1
    assert "Hata:" in stderr.getvalue()
    assert "Yalnızca I, V, X, L, C, D ve M" in stderr.getvalue()
    assert "Traceback" not in combined


def test_interactive_continues_after_errors() -> None:
    stdin = StringIO("XIV\nA\nB\nq\n")
    stdout, stderr = StringIO(), StringIO()
    code = main([], stdin=stdin, stdout=stdout, stderr=stderr)
    assert code == 0
    assert "14" in stdout.getvalue()
    assert stderr.getvalue().count("Hata:") == 2
    assert "Traceback" not in stderr.getvalue()


def test_quit_accepts_case_and_spaces() -> None:
    stdin = StringIO(" Q \n")
    code = main([], stdin=stdin, stdout=StringIO(), stderr=StringIO())
    assert code == 0


def test_end_of_input_exits_cleanly() -> None:
    code = main([], stdin=StringIO(""), stdout=StringIO(), stderr=StringIO())
    assert code == 0


def test_too_many_arguments() -> None:
    stderr = StringIO()
    code = main(["I", "V"], stdout=StringIO(), stderr=stderr)
    assert code == 1
    assert stderr.getvalue().startswith("Hata:")
    assert "Traceback" not in stderr.getvalue()
