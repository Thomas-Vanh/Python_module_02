class GardenError(Exception):
    def __init__(self, message):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, plant: str):
        self.plnt = plant
        message: str = f"The {plant} plant is wilting!"
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, litter: int):
        self.litter = litter
        message: str = f"Not enough litter only {litter} in the tank!"
        super().__init__(message)


def test_error() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()
    print("Testing PlantError...")
    try:
        raise PlantError("Tomato")
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    print()
    print("Testing WaterError...")
    try:
        raise WaterError(42)
    except WaterError as e:
        print(f"Caught WaterError: {e}")
    print()
    print("Testing catching all garden errors...")
    try:
        raise WaterError(42)
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    try:
        raise PlantError("Tomato")
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_error()
