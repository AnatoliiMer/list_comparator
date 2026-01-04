"""
Модуль для сравнения средних значений двух списков чисел.
"""


class ListComparator:
    """Класс для сравнения средних значений двух списков."""

    def __init__(self, list1=None, list2=None):
        """
        Инициализация класса с двумя списками.

        Args:
            list1 (list): Первый список чисел
            list2 (list): Второй список чисел
        """
        self.list1 = list1 if list1 is not None else []
        self.list2 = list2 if list2 is not None else []

    def calculate_average(self, numbers):
        """
        Вычисляет среднее значение списка чисел.

        Args:
            numbers (list): Список чисел

        Returns:
            float: Среднее значение списка

        Raises:
            ValueError: Если список пустой
        """
        if not numbers:
            raise ValueError("Список не может быть пустым")

        if not all(isinstance(num, (int, float)) for num in numbers):
            raise TypeError("Список должен содержать только числа")

        return sum(numbers) / len(numbers)

    def compare_averages(self):
        """
        Сравнивает средние значения двух списков.

        Returns:
            str: Сообщение о результате сравнения
        """
        try:
            avg1 = self.calculate_average(self.list1)
            avg2 = self.calculate_average(self.list2)

            if avg1 > avg2:
                return "Первый список имеет большее среднее значение"
            if avg2 > avg1:
                return "Второй список имеет большее среднее значение"
            return "Средние значения равны"

        except (ValueError, TypeError) as e:
            return f"Ошибка: {str(e)}"


def main():
    """Основная функция для демонстрации работы класса."""
    print("Программа для сравнения средних значений двух списков чисел")
    print("Введите числа для первого списка через пробел:")

    try:
        list1_input = input()
        list1 = [float(x) for x in list1_input.split()]

        print("Введите числа для второго списка через пробел:")
        list2_input = input()
        list2 = [float(x) for x in list2_input.split()]

        comparator = ListComparator(list1, list2)
        result = comparator.compare_averages()
        print(f"\nРезультат: {result}")

    except ValueError:
        print("Ошибка: Пожалуйста, вводите только числа!")
    except KeyboardInterrupt:
        print("\nПрограмма прервана пользователем")
    except EOFError:
        print("\nЗавершение ввода")
