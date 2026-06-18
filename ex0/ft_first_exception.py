def input_temperature(s: str) -> int:
    print(f"Input data is '{s}'")
    return (int(s))


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()
    temp: int = input_temperature("25")
    print(f"Temperature is now {temp}°C")
    print()
    try:
        input_temperature("abc")
    except ValueError as e:
        print(f"Caught input_temperature error: or: {e}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
