from abc import ABC, abstractmethod

class TransformCapability(ABC):
	def __init__(self, name: str):
		self._c_name = name
		self.transformed = False

	@abstractmethod
	def transform(self) -> str:
		pass

	@abstractmethod
	def revert(self) -> str:
		pass