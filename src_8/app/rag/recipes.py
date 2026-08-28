def generate_recipes(
    kcal_target: int = 1800,
    days: int = 1,
    meals_per_day: int = 3,
    allergies: list[str] = None,
    dislikes: list[str] = None,
    preferred_dish_types: list[str] = None,
    user_notes: str = ""
) -> dict:
    """
    Генерирует меню рецептов на основе калорийности, аллергий и предпочтений пользователя.
    """
    url = "https://rag.ocapp.ru/recipes"
    headers = {"Content-Type": "application/json"}

    payload = {
        "kcal_target": kcal_target,
        "days": days,
        "meals_per_day": meals_per_day,
        "allergies": allergies or [],
        "dislikes": dislikes or [],
        "preferred_dish_types": preferred_dish_types or ["Основное блюдо"],
        "user_notes": user_notes
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": f"Не удалось получить рецепты: {str(e)}"}
