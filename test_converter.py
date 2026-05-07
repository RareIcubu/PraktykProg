"""Testy jednostkowe dla modułu konwertera."""

import pytest
import converter


@pytest.mark.parametrize(
    "number, expected", [(0, "0"), (1, "1"), (5, "101"), (10, "1010"), (100, "1100100")]
)
def test_decimal_to_binary_valid(number, expected):
    """Sprawdza poprawność konwersji dla prawidłowych danych wejściowych."""
    assert converter.decimal_to_binary(number) == expected


@pytest.mark.parametrize("number", [-1, 101, 1000])
def test_decimal_to_binary_out_of_range(number):
    """Sprawdza, czy rzucany jest błąd dla liczb spoza zakresu 0-100."""
    with pytest.raises(ValueError):
        converter.decimal_to_binary(number)


@pytest.mark.parametrize("number", [5.5, "10", None])
def test_decimal_to_binary_invalid_type(number):
    """Sprawdza, czy rzucany jest błąd dla nieobsługiwanych typów danych."""
    with pytest.raises(TypeError):
        converter.decimal_to_binary(number)
