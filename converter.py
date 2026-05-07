"""Moduł konwertera liczb dziesiętnych na binarne."""


def decimal_to_binary(number) -> str:
    """
    Konwertuje liczbę całkowitą z zakresu 0-100 na ciąg znaków
    reprezentujący jej wartość w systemie binarnym.
    """
    if not isinstance(number, int) or isinstance(number, bool):
        raise TypeError("Liczba musi być liczbą całkowitą.")

    if number < 0 or number > 100:
        raise ValueError("Liczba musi być z zakresu 0 - 100.")

    # Konwersja na system binarny (funkcja bin() zwraca np. '0b101',
    # więc obcinamy prefiks '0b' za pomocą cięcia [2:])
    return bin(number)[2:]
