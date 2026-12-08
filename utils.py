"""Вспомогательные функции: безопасный ввод данных."""

from typing import Optional


def input_int(prompt: str, min_value: Optional[int] = None) -> int:
    """Запросить целое число.

    При некорректном вводе (не число или меньше min_value)
    запрос повторяется, программа не завершается.
    """
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print("Нужно ввести целое число, попробуйте ещё раз.")
            continue
        if min_value is not None and value < min_value:
            print(f"Число должно быть не меньше {min_value}.")
            continue
        return value


def input_text(prompt: str) -> str:
    """Запросить непустую строку, повторяя запрос при пустом вводе."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Строка не должна быть пустой.")
