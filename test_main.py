import unittest
from main import calculate_expression

class TestCalculateExpression(unittest.TestCase):
    def test_positive_numbers(self):
        # Тест з додатніми числами
        result = calculate_expression(2.0, 3.0, 4.0)
        self.assertAlmostEqual(result[0], 3.0)  # Середнє арифметичне
        self.assertAlmostEqual(result[1], 20.0)  # Максимум з виразів
        self.assertAlmostEqual(result[2], 8.0)  # Мінімальне число в кубі

    def test_negative_numbers(self):
        # Тест з від'ємними числами
        result = calculate_expression(-1.0, -2.0, -3.0)
        self.assertAlmostEqual(result[0], -2.0)  # Середнє арифметичне
        self.assertAlmostEqual(result[1], 9.0)  # Максимум з виразів
        self.assertAlmostEqual(result[2], -27.0)  # Мінімальне число в кубі

    def test_mixed_numbers(self):
        # Тест з додатніми та від'ємними числами
        result = calculate_expression(-1.0, 2.0, -3.0)
        self.assertAlmostEqual(result[0], -0.6666666666666666)  # Середнє арифметичне
        self.assertAlmostEqual(result[1], 3.0)  # Максимум з виразів
        self.assertAlmostEqual(result[2], -27.0)  # Мінімальне число в кубі

    def test_zero_included(self):
        # Тест з нулем
        result = calculate_expression(0.0, 5.0, -2.0)
        self.assertAlmostEqual(result[0], 1.0)  # Середнє арифметичне
        self.assertAlmostEqual(result[1], 6.0)  # Максимум з виразів
        self.assertAlmostEqual(result[2], -8.0)  # Мінімальне число в кубі

if __name__ == '__main__':
    unittest.main()
