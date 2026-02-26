import unittest
import os
from app.io.input import read_from_file_builtin, read_from_file_pandas


class TestInputFunctions(unittest.TestCase):
    def setUp(self):
        self.test_file = "data/test_temp.txt"
        with open(self.test_file, "w", encoding="utf-8") as f:
            f.write("Hello, unit tests!")

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_builtin_correct_content(self):
        """Тест 1: Перевірка правильності зчитаного контенту"""
        result = read_from_file_builtin(self.test_file)
        self.assertEqual(result, "Hello, unit tests!")

    def test_builtin_is_string(self):
        """Тест 2: Перевірка, що функція повертає саме рядок (str)"""
        result = read_from_file_builtin(self.test_file)
        self.assertIsInstance(result, str)

    def test_builtin_file_not_found(self):
        """Тест 3: Перевірка поведінки, якщо файлу не існує"""
        with self.assertRaises(FileNotFoundError):
            read_from_file_builtin("non_existent_file.txt")



    def test_pandas_content_exists(self):
        """Тест 1: Перевірка, що pandas зчитує текст із файлу"""
        result = read_from_file_pandas(self.test_file)
        self.assertIn("Hello", result)

    def test_pandas_output_type(self):
        """Тест 2: Перевірка типу вихідних даних (має бути рядок після to_string)"""
        result = read_from_file_pandas(self.test_file)
        self.assertIsInstance(result, str)

    def test_pandas_invalid_file(self):
        """Тест 3: Перевірка виклику помилки при відсутності файлу"""
        with self.assertRaises(Exception):
            read_from_file_pandas("missing_file.csv")