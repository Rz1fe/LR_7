def build_user_profile(user_id: int, **kwargs) -> dict:
    """Объединяет ID пользователя с дополнительной информацией в один словарь.

    Args:
        user_id: Обязательный идентификатор пользователя.
        **kwargs: Произвольные именованные аргументы (name, city и т.д.).

    Returns:
        Словарь, где 'user_id' объединён с дополнительными данными.
    """
    profile = {"user_id": user_id}
    profile.update(kwargs)
    return profile


profile = build_user_profile(101, name="Анна", status="online", email="anna@example.com")
print(profile)
