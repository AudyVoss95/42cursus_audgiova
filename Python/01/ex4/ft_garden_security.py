class Plant:
	def __init__(self, name: str = "Black Lotus", height: float = 1, age:int = 0, growth_rate: float = 1, max_height:float = 100) -> None:
		self._name: str = name
		self._height: float = 0
		self.set_height(height)
		self.set_age(age)
		self._age_days: int = 0
		self._growth_rate = growth_rate
		self._max_height = max_height
		self.show(prefix="Created: ")

	def show(self, prefix:str = "") -> None:
		height = f"{self._height: .1f}"
		age = f"{self._age_dayss} days old"		
		print(f"{prefix}{self._name}:{height}, {age}")

	def grow(self, cm: float | None = None) -> None:
		if cm is None:
			remaining = self._max_height - self._height
			self._height += round(remaining * (self._growth_rate - 1), 1)
			if self._height > self._max_height:
				self._height = self._max_height
			else:
				self.height += cm

	def age(self, days: int = 1)-> None:
		self.age_days += days
	def simulate_growth(self, days:int) -> None:
		self.show()
		for day in range(days):
			print(f"=== Day {day + 1} ===")
			self.grow()
			self.age()
			self.show()

	def set_height(self, height) -> None:
		if height < 0:
			print(f"Error, height can't be negative")
		else:			
			self._height = height
			print(f"Height updated: {self._height} cm")

	def set_age(self, age)-> None:
		if age < 0:
			print(f"Error, age can't be negative")
		else:			
			self._age_days = age
			print(f"Height updated: {self._age_days} cm")
	def get_height(self) -> float:
		return round(self._height)
	def get_age(self) -> int:
		return(self._age_days)	
