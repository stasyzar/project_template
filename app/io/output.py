import pandas as pd


def output_to_console(data):
    """
    Виводить отримані дані у консоль.

    Args:
        data (str): Дані для виводу.
    """
    print("--- Результат виводу ---")
    print(data)
    print("------------------------")


def write_to_file_builtin(file_path, data):
    """
    Записує текст у файл, використовуючи стандартні методи Python.

    Args:
        file_path (str): Шлях, за яким буде створено/оновлено файл.
        data (str): Текст для запису.
    """
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(data)


def write_to_file_pandas(file_path, data):
    """
    Записує дані у файл за допомогою pandas (додаткова функція для структури)[cite: 128].

    Args:
        file_path (str): Шлях до файлу.
        data (str): Текст або об'єкт для запису.
    """
    df = pd.DataFrame([data])
    df.to_csv(file_path, index=False, header=False)