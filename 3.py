def calc_avg(numbers: list) -> float:
    """Вычисляет среднее арифметическое чисел в списке.

    Args:
        numbers: Список чисел для вычисления среднего.

    Returns:
        Среднее арифметическое элементов списка.
        Для пустого списка возвращает 0.0.
    """
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


def fmt_fio(parts: list, capitalize: bool = True) -> str:
    """Соединяет части ФИО в единую строку с опциональной капитализацией.

    Args:
        parts: Список частей имени (фамилия, имя, отчество и т.д.).
        capitalize: Если True, каждое слово пишется с заглавной буквы.
            По умолчанию True.

    Returns:
        Строку с ФИО, при необходимости с капитализацией каждого слова.
    """
    fio = " ".join(parts)
    if capitalize:
        return fio.title()
    return fio


def filter_scores(data_dict: dict, min_value: int) -> dict:
    """Отфильтровывает словарь, оставляя только значения не ниже порога.

    Args:
        data_dict: Исходный словарь с числовыми значениями.
        min_value: Минимальное пороговое значение (включительно).

    Returns:
        Новый словарь только с парами key: value, где value >= min_value.
    """
    result = {}
    for key, value in data_dict.items():
        if value >= min_value:
            result[key] = value
    return result


# Примеры выполнения
print(calc_avg([10, 20, 30, 40]))
print(fmt_fio(["петров", "иван", "сергеевич"]))
print(fmt_fio(["сидорова", "анна", "валерьевна"], capitalize=False))
scores = {"math": 95, "history": 78, "english": 88, "art": 92}
print(filter_scores(scores, 90))
