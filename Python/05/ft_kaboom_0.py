import alchemy.grimoire


def main() -> None:
    print("=== Kaboom 0 ===")
    print("Testing record light spell: ", end="")
    print(f"{alchemy.grimoire.light_spell_record("Fantasy",
          "Earth, wind and fire")}")


if __name__ == "__main__":
    main()
