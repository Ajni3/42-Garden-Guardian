class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


def water_plant(plant_name):
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water:  '{plant_name}'")
    print(f"Watering {plant_name}: \t[OK]")


def test_watering_system(plants_to_water):
    print("Opening watering system")
    try:
        for plant in plants_to_water:
            water_plant(plant)

    except PlantError as e:
        print(f"Caught PlantError:  {e}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    print("\nTesting valid plants...")
    test_watering_system(["Tomato", "Lettuce", "Carrots"])
    print("\nTesting invalid plants...")
    test_watering_system(["Tomato", "lettuce", "Carrots"])
    print("\nCleanup always happens, even with errors!")
