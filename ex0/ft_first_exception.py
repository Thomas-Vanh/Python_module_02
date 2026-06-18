def input_temperature(s: str) -> int:
    print(f"Input data is '{s}'")
    print(f"Temperature is now {int(s)}°C")
    return (int(s))


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()
    try:
        input_temperature("25")
        print()
        input_temperature("abc")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
