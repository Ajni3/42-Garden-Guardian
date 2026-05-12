def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature():
    print("=== Garden Temperature ===")

    try:
        val1 = "25"
        print(f"\nInput data is '{val1}'")
        try:
            temp1 = input_temperature(val1)
            print(f"Temperature is now {temp1}°C")
        except Exception as e:
            print(f"Caught input_temperature error: {e}")

        val2 = "abc"
        print(f"\nInput data is '{val2}'")

        try:
            temp2 = input_temperature(val2)
            print(f"Temperature is now {temp2}°C")
        except Exception as e:
            print(f"Caught input_temperature error: {e}")

    finally:
        print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
