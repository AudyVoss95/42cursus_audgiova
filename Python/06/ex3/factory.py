from abc import ABC, abstractmethod
from .creature import Creature
from .flame_family import Flameling, Pyrodon
from .transform_family import Shiftling, Morphagon

class CreateFactory(ABC):

	@abstractmethod
	def create_base(self) -> Creature:
		pass

	@abstractmethod
	def create_evolved(self) -> Creature:
		pass

class FlameFactory(CreateFactory):
	def create_base(self) -> Creature:
		return Flameling()

	def create_evolved(self) -> Creature:
		return Pyrodon()

class TransformFactory(CreateFactory):
	def create_base(self) -> Creature:
		return Shiftling()

	def create_evolved(self) -> Creature:
		return Morphagon()