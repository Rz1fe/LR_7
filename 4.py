call_counter = 0


def increment_counter() -> None:
    """Увеличивает глобальный счётчик вызовов call_counter на 1.

    Args:
        Нет аргументов.

    Returns:
        Ничего не возвращает.
    """
    global call_counter
    call_counter += 1


increment_counter()
increment_counter()
increment_counter()
print(call_counter)
