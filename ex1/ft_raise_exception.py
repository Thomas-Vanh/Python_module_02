def input_temperature(s: str) -> int:
    print(f"input data is '{s}'")
    n = int(s)
    if n < 0:
        raise Exception(f"{n}°C is too cold for plants (min 0°C)")
    elif n > 40:
        raise Exception(f"{n}°C is too hot for plants (max 40°C)")
    return (n)


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()
    temp: int = input_temperature("25")
    print(f"Temperature is now {temp}°C")
    print()
    try:
        input_temperature("abc")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    print()
    try:
        input_temperature("100")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
    print()
    try:
        input_temperature("-50")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
