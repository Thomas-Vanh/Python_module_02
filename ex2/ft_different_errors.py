def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    if operation_number == 1:
        1 / 0
    if operation_number == 2:
        open("unknown_txt.txt")
    if operation_number == 3:
        42 + "plante"
    else:
        return


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    for i in range(3):
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, TypeError) as e:
            print(f"Caught {type(e).__name__}: {e}")
    print("Operation completed successfully")
    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
