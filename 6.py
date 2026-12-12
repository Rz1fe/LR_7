def find_common_elements(list1: list, list2: list) -> list:
    """Находит общие элементы двух списков без дубликатов.

    Args:
        list1: Первый список.
        list2: Второй список.

    Returns:
        Новый список с элементами, присутствующими в обоих списках,
        без дубликатов. Порядок элементов сохраняется из list1.
    """
    common = []
    for item in list1:
        if item in list2 and item not in common:
            common.append(item)
    return common


list1 = [1, 2, 3, 4, 5, 5]
list2 = [4, 5, 6, 7, 8, 5]
common = find_common_elements(list1, list2)
print(common)
