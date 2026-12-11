class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def check_plant(plant_name: str, is_wilting: bool) -> None:
    if is_wilting:
        raise PlantError(f"The {plant_name} is wilting!")


def check_water(tank_level: int, is_needed: int) -> None:
    if tank_level < is_needed:
        raise WaterError("Not enought water int the tank!")


def test_plant_error() -> None:
    print("Testing PlantError...")
    try:
        check_plant("tomato", True)
    except PlantError as error:
        print(f"Caught PlantError: {error}")


def test_water_error() -> None:
    print("Testing WaterError...")
    try:
        check_water(2, 10)
    except WaterError as error:
        print(f"Caught WaterError: {error}")


def test_garden_error() -> None:
    print("Testing catching all garden errors...")
    try:
        check_plant("tomato", True)
    except GardenError as error:
        print(f"Caught GardenError: {error}")
    try:
        check_water(2, 10)
    except GardenError as error:
        print(f"Caught GardenError: {error}")


def test_custom_errors() -> None:
    print("=== Custon Garden Errors Demo ===\n")
    test_plant_error()
    print()
    test_water_error()
    print()
    test_garden_error()
    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()
