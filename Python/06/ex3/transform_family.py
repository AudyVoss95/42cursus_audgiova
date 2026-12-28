from .creature import Creature
from .capability import TransformCapability

class Shiftling(Creature, TransformCapability):
	def __init__(self):
		super().__init__("Shiftling", "Normal")

	def attack(self) -> str:
		if self.transformed:
			return f"{self._c_name} performs a boosted strike!"
		return f"{self._c_name} attacks normally."

	def transform(self) -> str:
		self.transformed = True
		return f"{self._c_name} shifts into a sharper form!"
	
	def revert(self) -> str:
		self.transformed = False
		return f"{self._c_name} returns to normal!"

class Morphagon(Creature, TransformCapability):
	def __init__(self):
		super().__init__("Morphagon", "Normal/Dragon")

	def attack(self) -> str:
		if self.transformed:
			return f"{self._c_name} unleashes a devastating morph strikes!"
		return f"{self._c_name} attacks normally"

	def transform(self) -> str:
		self.transformed = True
		return f"{self._c_name} morphs into a dragonic battle form!"

	def revert(self) -> str:
		self.transformed = False
		return f"{self._c_name} stabilizes its form."