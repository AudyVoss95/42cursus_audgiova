from .light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    veredict = validate_ingredients(ingredients)
    if veredict.endswith("INVALID"):
        return f"Spell rejected: {spell_name} ({veredict})"
    return f"Spell recorded: {spell_name} ({veredict})"
