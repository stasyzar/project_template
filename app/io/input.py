import pandas as pd


def input_text_from_console():
    """
    Зчитує текст, введений користувачем безпосередньо в консоль.

    Returns:
        str: Текст, введений користувачем.
    """
    user_input = input("Будь ласка, введіть ваш текст: ")
    return user_input


def read_from_file_builtin(file_path):
    """
    Зчитує вміст текстового файлу, використовуючи стандартні засоби Python.

    Args:
        file_path (str): Шлях до файлу для читання.

    Returns:
        str: Вміст файлу.
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def read_from_file_pandas(file_path):
    """
    Зчитує дані з файлу (наприклад, CSV) за допомогою бібліотеки pandas.

    Args:
        file_path (str): Шлях до файлу.

    Returns:
        str: Вміст файлу у форматі рядка.
    """
    df = pd.read_csv(file_path, header=None)
    return df.to_string(index=False, header=False)