def record_spell(spell_name: str, ingredients: str) -> str:
    from .validator import validate_ingredients
    validation = validate_ingredients(ingredients)

    if validation ==  f"{ingredients} - VALID":
        return f"Spell recorded: {spell_name} ({validation})"
    else:
        return f"Spell rejected: {spell_name} ({validation})"