from ex4 import (
    BattleStrategy,
    NormalStrategy,
    AggressiveStrategy,
    InvalidStrategy
)
from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("***Tournament***" f"\n{len(opponents)} opponents involved")
    try:
        for i in range(len(opponents)):
            for j in range(i + 1, len(opponents)):
                first_factory, first_strategy = opponents[i]
                second_factory, second_strategy = opponents[j]
                first = first_factory.create_base()
                second = second_factory.create_base()
                print("\n* Battle *")
                print(first.describe())
                print(" vs.")
                print(second.describe())
                print(" now fight!")
                first_strategy.act(first)
                second_strategy.act(second)
    except InvalidStrategy as e:
        print(f"Battle error, aborting tournament: {e}")


def main() -> None:
    flame = FlameFactory()
    transform = TransformCreatureFactory()
    normal = NormalStrategy()
    agressive = AggressiveStrategy()

    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Shiftling+Aggressive) ]")
    battle([(flame, normal), (transform, agressive)])

    print("\nTournament 1 (error)")
    print(" [ (Shiftling+Aggressive), (Flameling+Aggresive) ]")
    battle([(transform, agressive), (flame, agressive)])


if __name__ == "__main__":
    main()
