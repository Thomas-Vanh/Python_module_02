class PlantError(Exception):
    def __init__(self, plant: str) -> None:
        self.plnt = plant
        message: str = f"Invalid plant name to water: '{plant}'"
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(plant_name)


def test_watering_system():
    print("=== Garden Watering System ===")
    print("Testing valid plants...")
    try:
        print("Opening watering system")
        water_plant("Tomato")
        water_plant("Lettuce")
        water_plant("Carrote")
    finally:
        print("Closing water system\n")
    print("Testing invalid plants...")
    try:
        print("Opening watering system")
        water_plant("Tomato")
        water_plant("lettuce")
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print("...ending tests and returning to main")
        return
    finally:
        print("Closing water system")


if __name__ == "__main__":
    test_watering_system()
