def input_temperature(temp_str: str) -> int:
    temp_int = int(temp_str)
    return temp_int


def test_temperature() -> None:
    for temp in ["25", "abc"]:
        print(f"Input data is '{temp}'")
        try:
            temperature = input_temperature(temp)
            print(f"Temperature is now {temperature}ºC")
        except ValueError as error:
            print(f"Caught input_temperature error {error}")
        print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
