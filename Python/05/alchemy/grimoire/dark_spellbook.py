from dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    return ["bats", "frogs", "arsenic", "eye-ball"]


def dark_spell_record(spell_name, ingredients) -> str:
    veridict = validate_ingredients()
    if veridict.endswith("INVALID"):
        return f"Spell reject: {spell_name} ({veridict})"
    return f"Spell recorded: {spell_name}({veridict})"
