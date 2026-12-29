from abc import ABC, abstractmethod
from ex3.creature import Creature
from ex3.capability import TransformCapability


class InvalidStrategy(Exception):
    def __init__(self, creature: Creature, strategy: str) -> None:
        super().__init__(
            f"Invalid Creature '{creature.c_name}' "
            f"for this {strategy} strategy"
        )


class BattleStrategy(ABC):

    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass


class NormalStrategy(BattleStrategy):

    def __init__(self) -> None:
        super().__init__("normal")

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategy(creature, self.name)
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):

    def __init__(self) -> None:
        super().__init__("agressive")

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not isinstance(creature, TransformCapability):
            raise InvalidStrategy(creature, self.name)
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())
