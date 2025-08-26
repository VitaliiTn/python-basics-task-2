import pytest
from main import calculate_expression

def test_positive_numbers():
    """Тест з додатніми числами"""
    result = calculate_expression(2.0, 3.0, 4.0)
    assert pytest.approx(result[0]) == 3.0  # Середнє арифметичне
    assert pytest.approx(result[1]) == 20.0  # Максимум з виразів
    assert pytest.approx(result[2]) == 8.0  # Мінімальне число в кубі

def test_negative_numbers():
    """Тест з від'ємними числами"""
    result = calculate_expression(-1.0, -2.0, -3.0)
    assert pytest.approx(result[0]) == -2.0  # Середнє арифметичне
    assert pytest.approx(result[1]) == 9.0  # Максимум з виразів
    assert pytest.approx(result[2]) == -27.0  # Мінімальне число в кубі

def test_mixed_numbers():
    """Тест з додатніми та від'ємними числами"""
    result = calculate_expression(-1.0, 2.0, -3.0)
    assert pytest.approx(result[0]) == -0.6666666666666666  # Середнє арифметичне
    assert pytest.approx(result[1]) == 1.0  # Максимум з виразів: max((2+(-3))*(-1), (2+(-1))*(-3))
    assert pytest.approx(result[2]) == -27.0  # Мінімальне число в кубі

def test_zero_included():
    """Тест з нулем"""
    result = calculate_expression(0.0, 5.0, -2.0)
    assert pytest.approx(result[0]) == 1.0  # Середнє арифметичне
    assert pytest.approx(result[1]) == 0.0  # Максимум з виразів: max((5+(-2))*0, (5+0)*(-2))
    assert pytest.approx(result[2]) == -8.0  # Мінімальне число в кубі
