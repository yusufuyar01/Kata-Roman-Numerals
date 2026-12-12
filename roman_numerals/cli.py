"""Komut satırından Roma sayısı çevirir."""

import sys
from typing import TextIO

from roman_numerals.converter import convert
from roman_numerals.exceptions import InvalidRomanNumeralError

_PROMPT = "Roma sayısı (çıkmak için q): "
_USAGE_ERROR = "Hata: Yalnızca bir Roma sayısı verin.\n"


def main(
    argv: list[str] | None = None,
    stdin: TextIO | None = None,
    stdout: TextIO | None = None,
    stderr: TextIO | None = None,
) -> int:
    """Roma sayısı çeviricisini komut satırından çalıştırır.

    Tek argüman sonucu yazar. Argüman yoksa satır satır okur; ``q`` ile çıkar.
    Hatalı girdi programı çökertmez.

    Returns:
        Başarıda 0, hatalı argümanda 1.
    """
    if argv is None:
        argv = sys.argv[1:]
    use_process_streams = stdin is None and stdout is None and stderr is None
    if stdin is None:
        stdin = sys.stdin
    if stdout is None:
        stdout = sys.stdout
    if stderr is None:
        stderr = sys.stderr
    if use_process_streams:
        _use_utf8(stdout)
        _use_utf8(stderr)
    if len(argv) > 1:
        stderr.write(_USAGE_ERROR)
        return 1
    if len(argv) == 1:
        return _report(argv[0], stdout, stderr)
    return _interactive(stdin, stdout, stderr)


def _report(roman: str, stdout: TextIO, stderr: TextIO) -> int:
    try:
        value = convert(roman)
    except InvalidRomanNumeralError as error:
        stderr.write(f"Hata: {error}\n")
        return 1
    stdout.write(f"{value}\n")
    return 0


def _interactive(stdin: TextIO, stdout: TextIO, stderr: TextIO) -> int:
    while True:
        stdout.write(_PROMPT)
        try:
            line = stdin.readline()
        except EOFError:
            stdout.write("\n")
            return 0
        if line == "":
            stdout.write("\n")
            return 0
        if line.strip().lower() == "q":
            return 0
        _report(line, stdout, stderr)


def _use_utf8(stream: TextIO) -> None:
    reconfigure = getattr(stream, "reconfigure", None)
    if callable(reconfigure):
        reconfigure(encoding="utf-8", errors="replace")
