def format_report(report_title: str, *data: str, **properties) -> None:
    """Выводит отформатированный отчёт с данными и метаданными.

    Args:
        report_title: Название отчёта (обязательный аргумент).
        *data: Пункты отчёта (произвольное количество строк).
        **properties: Метаданные отчёта (author, date и т.д.).

    Returns:
        Ничего не возвращает, выводит отчёт на экран.
    """
    line = "-" * 30
    print(line)
    print(f"--- Отчет: {report_title} ---")
    print(line)
    print("Данные:")
    for item in data:
        print(f" - {item}")
    print()
    print("Свойства:")
    for key, value in properties.items():
        print(f" - {key}: {value}")
    print(line)


format_report(
    "Ежедневный отчет",
    "Продажи выросли на 10%",
    "Новых клиентов: 5",
    author="Сидоров А.В.",
    date="2025-11-04"
)
