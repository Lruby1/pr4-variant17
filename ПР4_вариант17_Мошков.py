import random


def read_positive_int(message):
    """Считывает положительное целое число с проверкой ввода."""
    while True:
        value = input(message).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Ошибка: введите положительное целое число.")


def read_int(message):
    """Считывает целое число с проверкой ввода."""
    while True:
        value = input(message).strip()
        try:
            return int(value)
        except ValueError:
            print("Ошибка: необходимо ввести целое число.")


def create_array(height, width):
    """Создаёт двумерный массив заданного размера."""
    while True:
        print("\nСоздание массива:")
        print("  1. Заполнить вручную")
        print("  2. Заполнить случайными числами")
        print("  0. Назад")
        choice = input("Выберите способ: ").strip()

        if choice == "1":
            array = []
            for row_index in range(height):
                row = []
                for column_index in range(width):
                    message = (
                        f"Введите элемент "
                        f"[{row_index}][{column_index}]: "
                    )
                    row.append(read_int(message))
                array.append(row)
            return array
        if choice == "2":
            return [
                [random.randint(0, 100) for _ in range(width)]
                for _ in range(height)
            ]
        if choice == "0":
            return None
        print("Ошибка: выберите 1, 2 или 0.")


def show_array(array, title="Текущий массив"):
    """Выводит двумерный массив на экран с заголовком."""
    if array is None:
        print("Массив еще не создан.")
        return
    print(f"\n{title}:")
    print(
        "      "
        + "".join(f"{column:>6}" for column in range(len(array[0])))
    )
    for row_index, row in enumerate(array):
        print(
            f"{row_index:>4}: "
            + "".join(f"{value:>6}" for value in row)
        )


def sum_rows_and_columns(array):
    """Возвращает суммы элементов по строкам и по столбцам."""
    row_sums = [sum(row) for row in array]
    column_sums = [
        sum(array[row][column] for row in range(len(array)))
        for column in range(len(array[0]))
    ]
    return row_sums, column_sums


def average_columns(array):
    """Возвращает среднее арифметическое по каждому столбцу."""
    height = len(array)
    return [
        sum(array[row][column] for row in range(height)) / height
        for column in range(len(array[0]))
    ]


def sort_columns(array):
    """Сортирует элементы каждого столбца по возрастанию."""
    height = len(array)
    width = len(array[0])
    result = [row[:] for row in array]
    for column in range(width):
        values = sorted(result[row][column] for row in range(height))
        for row in range(height):
            result[row][column] = values[row]
    return result


def max_average_row(array):
    """Находит строку с максимальным средним арифметическим."""
    averages = [sum(row) / len(row) for row in array]
    best_index = max(range(len(averages)), key=lambda index: averages[index])
    return best_index, averages[best_index], averages


def min_of_row_max(array):
    """Находит минимальный среди максимальных элементов строк."""
    row_maxima = [max(row) for row in array]
    min_value = min(row_maxima)
    for row_index, row in enumerate(array):
        if row_maxima[row_index] == min_value:
            return (
                min_value,
                row_index,
                row.index(min_value),
                row_maxima,
            )


def show_functions(array):
    """Меню функций обработки двумерного массива (вариант 17)."""
    if array is None:
        print("Сначала создайте массив (пункт 2 главного меню).")
        return

    while True:
        print("\nФункции обработки массива (вариант 17):")
        print("  а) 1. Сумма элементов каждого столбца и строки")
        print("  б) 2. Среднее арифметическое каждого столбца")
        print("  в) 3. Сортировка элементов каждого столбца")
        print("  г) 4. Номер строки с максимальным средним")
        print("  д) 5. Минимальный среди максимальных элементов строк")
        print("  0. Назад")
        choice = input("Выберите функцию: ").strip().lower()

        if choice in ("1", "а", "a"):
            row_sums, column_sums = sum_rows_and_columns(array)
            print("\nСуммы элементов по строкам:")
            for row_index, value in enumerate(row_sums):
                print(f"  Строка {row_index}: {value}")
            print("Суммы элементов по столбцам:")
            for column_index, value in enumerate(column_sums):
                print(f"  Столбец {column_index}: {value}")
            input("\nНажмите Enter, чтобы вернуться в меню...")
        elif choice in ("2", "б", "b"):
            averages = average_columns(array)
            print("\nСреднее арифметическое по столбцам:")
            for column_index, value in enumerate(averages):
                print(f"  Столбец {column_index}: {value:.2f}")
            input("\nНажмите Enter, чтобы вернуться в меню...")
        elif choice in ("3", "в", "v"):
            sorted_array = sort_columns(array)
            show_array(
                sorted_array,
                "Массив после сортировки каждого столбца",
            )
            input("\nНажмите Enter, чтобы вернуться в меню...")
        elif choice in ("4", "г", "g"):
            best_index, best_average, averages = max_average_row(array)
            print("\nСреднее арифметическое по строкам:")
            for row_index, value in enumerate(averages):
                print(f"  Строка {row_index}: {value:.2f}")
            print(
                "Номер строки с максимальным средним арифметическим: "
                f"{best_index}"
            )
            print(f"Максимальное среднее арифметическое: {best_average:.2f}")
            input("\nНажмите Enter, чтобы вернуться в меню...")
        elif choice in ("5", "д", "d"):
            min_value, row_index, column_index, row_maxima = (min_of_row_max(array))
            print("\nМаксимальные элементы по строкам:")
            for index, value in enumerate(row_maxima):
                print(f"  Строка {index}: {value}")
            print(f"Минимальный среди максимальных элементов: {min_value}")
            print(
                f"Номер строки: {row_index}, "
                f"номер столбца: {column_index}"
            )
            input("\nНажмите Enter, чтобы вернуться в меню...")
        elif choice == "0":
            return
        else:
            print("Ошибка: выберите пункт от 0 до 5 или букву а-д.")


def main():
    """Точка входа программы."""
    array = None
    height = 0
    width = 0

    print("Практическая работа №4. Работа с ветками в Git")
    print("Вариант 17. Обработка двумерного массива")

    while True:
        print("\n===== ГЛАВНОЕ МЕНЮ =====")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = input("Выберите пункт меню: ").strip()

        if choice == "1":
            height = read_positive_int("Введите высоту массива: ")
            width = read_positive_int("Введите ширину массива: ")
            array = None
            print(f"Размер массива установлен: {height} x {width}.")
        elif choice == "2":
            if height == 0 or width == 0:
                print("Сначала задайте размер массива (пункт 1).")
            else:
                created = create_array(height, width)
                if created is not None:
                    array = created
                    print("Массив успешно создан.")
        elif choice == "3":
            show_array(array)
        elif choice == "4":
            show_functions(array)
        elif choice == "5":
            print("Работа программы завершена.")
            break
        else:
            print("Ошибка: выберите пункт от 1 до 5.")


if __name__ == "__main__":
    main()
