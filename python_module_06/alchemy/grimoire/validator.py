def validate_ingredients(ingredients: str) -> str:
    valid_list = ["fire", "water", "earth", "air"]
    for item in valid_list:
        if item == ingredients:
            return f"{ingredients} - VALID"
        elif item in ingredients:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
