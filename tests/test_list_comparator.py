"""
Тесты для модуля сравнения списков.
"""

import pytest
from unittest.mock import patch, MagicMock
from src.list_comparator import ListComparator, main


class TestListComparator:
    """Класс тестов для ListComparator."""

    def test_calculate_average_normal_case(self):
        """Тест вычисления среднего для нормального случая."""
        comparator = ListComparator()
        numbers = [1, 2, 3, 4, 5]
        expected = 3.0
        assert comparator.calculate_average(numbers) == expected

    def test_calculate_average_with_float(self):
        """Тест вычисления среднего с числами с плавающей точкой."""
        comparator = ListComparator()
        numbers = [1.5, 2.5, 3.5]
        expected = 2.5
        assert comparator.calculate_average(numbers) == expected

    def test_calculate_average_empty_list(self):
        """Тест вычисления среднего для пустого списка."""
        comparator = ListComparator()
        with pytest.raises(ValueError, match="Список не может быть пустым"):
            comparator.calculate_average([])

    def test_calculate_average_non_numeric(self):
        """Тест вычисления среднего для списка с нечисловыми значениями."""
        comparator = ListComparator()
        with pytest.raises(TypeError, match="Список должен содержать только числа"):
            comparator.calculate_average([1, 2, 'a', 4])

    def test_compare_averages_first_greater(self):
        """Тест сравнения, когда первый список имеет большее среднее."""
        list1 = [10, 20, 30]  # Среднее: 20
        list2 = [1, 2, 3]  # Среднее: 2
        comparator = ListComparator(list1, list2)
        result = comparator.compare_averages()
        assert result == "Первый список имеет большее среднее значение"

    def test_compare_averages_second_greater(self):
        """Тест сравнения, когда второй список имеет большее среднее."""
        list1 = [1, 2, 3]  # Среднее: 2
        list2 = [10, 20, 30]  # Среднее: 20
        comparator = ListComparator(list1, list2)
        result = comparator.compare_averages()
        assert result == "Второй список имеет большее среднее значение"

    def test_compare_averages_equal(self):
        """Тест сравнения, когда средние значения равны."""
        list1 = [1, 2, 3]  # Среднее: 2
        list2 = [2, 2, 2]  # Среднее: 2
        comparator = ListComparator(list1, list2)
        result = comparator.compare_averages()
        assert result == "Средние значения равны"

    def test_compare_averages_empty_first_list(self):
        """Тест сравнения с пустым первым списком."""
        list1 = []
        list2 = [1, 2, 3]
        comparator = ListComparator(list1, list2)
        result = comparator.compare_averages()
        assert "Ошибка: Список не может быть пустым" in result

    def test_compare_averages_empty_second_list(self):
        """Тест сравнения с пустым вторым списком."""
        list1 = [1, 2, 3]
        list2 = []
        comparator = ListComparator(list1, list2)
        result = comparator.compare_averages()
        assert "Ошибка: Список не может быть пустым" in result

    def test_compare_averages_both_empty(self):
        """Тест сравнения с обоими пустыми списками."""
        list1 = []
        list2 = []
        comparator = ListComparator(list1, list2)
        result = comparator.compare_averages()
        assert "Ошибка: Список не может быть пустым" in result

    def test_compare_averages_non_numeric_in_list(self):
        """Тест сравнения с нечисловыми значениями в списке."""
        list1 = [1, 2, 'a']
        list2 = [4, 5, 6]
        comparator = ListComparator(list1, list2)
        result = comparator.compare_averages()
        assert "Ошибка: Список должен содержать только числа" in result

    def test_compare_averages_single_element_lists(self):
        """Тест сравнения списков с одним элементом."""
        list1 = [100]
        list2 = [50]
        comparator = ListComparator(list1, list2)
        result = comparator.compare_averages()
        assert result == "Первый список имеет большее среднее значение"

    def test_compare_averages_negative_numbers(self):
        """Тест сравнения списков с отрицательными числами."""
        list1 = [-1, -2, -3]  # Среднее: -2
        list2 = [-4, -5, -6]  # Среднее: -5
        comparator = ListComparator(list1, list2)
        result = comparator.compare_averages()
        assert result == "Первый список имеет большее среднее значение"

    def test_compare_averages_mixed_numbers(self):
        """Тест сравнения списков со смешанными положительными и отрицательными числами."""
        list1 = [-10, 0, 10]  # Среднее: 0
        list2 = [-5, 0, 5]  # Среднее: 0
        comparator = ListComparator(list1, list2)
        result = comparator.compare_averages()
        assert result == "Средние значения равны"

    def test_constructor_with_no_args(self):
        """Тест конструктора без аргументов."""
        comparator = ListComparator()
        assert comparator.list1 == []
        assert comparator.list2 == []

    def test_constructor_with_args(self):
        """Тест конструктора с аргументами."""
        list1 = [1, 2, 3]
        list2 = [4, 5, 6]
        comparator = ListComparator(list1, list2)
        assert comparator.list1 == list1
        assert comparator.list2 == list2

    def test_constructor_with_none(self):
        """Тест конструктора с None значениями."""
        comparator = ListComparator(None, None)
        assert comparator.list1 == []
        assert comparator.list2 == []

    def test_constructor_mixed_args(self):
        """Тест конструктора со смешанными аргументами."""
        list1 = [1, 2, 3]
        comparator = ListComparator(list1, None)
        assert comparator.list1 == list1
        assert comparator.list2 == []

    def test_compare_averages_exception_handling_type_error(self):
        """Тест обработки исключения TypeError в compare_averages."""
        comparator = ListComparator(['a', 'b'], [1, 2])
        result = comparator.compare_averages()
        assert "Ошибка:" in result
        assert "Список должен содержать только числа" in result

    def test_compare_averages_exception_handling_value_error(self):
        """Тест обработки исключения ValueError в compare_averages."""
        comparator = ListComparator([], [1, 2])
        result = comparator.compare_averages()
        assert "Ошибка:" in result
        assert "Список не может быть пустым" in result


class TestMainFunction:
    """Тесты для основной функции."""

    @patch('src.list_comparator.input')
    def test_main_normal_case(self, mock_input):
        """Тест основной функции для нормального случая."""
        mock_input.side_effect = ["1 2 3", "4 5 6"]

        with patch('src.list_comparator.print') as mock_print:
            main()

            # Проверяем, что вызовов print было достаточно
            assert mock_print.call_count >= 2

    @patch('src.list_comparator.input')
    def test_main_with_invalid_input(self, mock_input):
        """Тест основной функции с неверным вводом."""
        mock_input.side_effect = ["1 2 a", "4 5 6"]  # Неверный ввод в первом списке

        with patch('src.list_comparator.print') as mock_print:
            main()

            # Проверяем, что была выведена ошибка
            error_message_found = False
            for call in mock_print.call_args_list:
                args, _ = call
                if "Ошибка:" in str(args[0]):
                    error_message_found = True
                    break

            assert error_message_found

    @patch('src.list_comparator.input')
    def test_main_keyboard_interrupt(self, mock_input):
        """Тест основной функции при прерывании клавиатурой."""
        mock_input.side_effect = KeyboardInterrupt()

        with patch('src.list_comparator.print') as mock_print:
            main()

            # Проверяем, что было выведено сообщение о прерывании
            interrupt_message_found = False
            for call in mock_print.call_args_list:
                args, _ = call
                if "Программа прервана пользователем" in str(args[0]):
                    interrupt_message_found = True
                    break

            assert interrupt_message_found

    @patch('src.list_comparator.input')
    def test_main_eof_error(self, mock_input):
        """Тест основной функции при EOFError."""
        mock_input.side_effect = EOFError()

        with patch('src.list_comparator.print') as mock_print:
            main()

            # Проверяем, что было выведено сообщение о завершении ввода
            eof_message_found = False
            for call in mock_print.call_args_list:
                args, _ = call
                if "Завершение ввода" in str(args[0]):
                    eof_message_found = True
                    break

            assert eof_message_found

    @patch('src.list_comparator.input')
    def test_main_with_empty_input(self, mock_input):
        """Тест основной функции с пустым вводом."""
        mock_input.side_effect = ["", "1 2 3"]  # Пустой первый список

        with patch('src.list_comparator.print') as mock_print:
            main()

            # Должен создаться пустой список, который вызовет ошибку
            error_message_found = False
            for call in mock_print.call_args_list:
                args, _ = call
                if "Ошибка:" in str(args[0]):
                    error_message_found = True
                    break

            assert error_message_found


if __name__ == "__main__":
    pytest.main(["-v", "--cov=src.list_comparator", "--cov-report=term-missing"])