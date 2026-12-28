from .creature import Creature

class Flameling(Creature):
	def __init__(self):
		super().__init__("Flameling", "Fire")

	def attack(self) -> str:
		return(f"{self._c_name} uses Ember!")

class Pyrodon(Creature):
	def __init__(self):
		super().__init__("Pyrodon", "Fire/Flying")

	def attack(self) -> str:
		print(f"{self._c_name} uses Flamethrower!")