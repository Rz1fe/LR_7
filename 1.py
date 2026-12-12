def sum_numbers(*args: float) -> float:
    """Складывает произвольное количество числовых аргументов.

    Args:
        *args: Числа для суммирования.

    Returns:
        Сумма всех переданных чисел. Для пустого набора — 0.
    """
    total = 0
    for num in args:
        total += num
    return total


print(sum_numbers(1, 2, 3, 4, 5))
