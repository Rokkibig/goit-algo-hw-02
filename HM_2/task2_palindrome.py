# task2_palindrome.py — Перевірка паліндрома за допомогою collections.deque
from __future__ import annotations

import sys
from collections import deque


def is_palindrome(text: str) -> bool:
    """
    Перевіряє, чи є рядок паліндромом, використовуючи deque.
    Ігнорує регістр, пробіли та неалфанумеричні символи.
    """
    normalized = [ch.lower() for ch in text if ch.isalnum()]
    d = deque(normalized)

    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True


def main(argv: list[str]) -> None:
    if len(argv) < 2:
        print("Використання: python task2_palindrome.py \"Ваш рядок\"")
        return
    text = " ".join(argv[1:])
    result = is_palindrome(text)
    print(f"Паліндром: {result}")


if __name__ == "__main__":
    main(sys.argv)
