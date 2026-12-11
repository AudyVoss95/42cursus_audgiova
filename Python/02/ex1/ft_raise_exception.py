def input_temperature(temp_str: str) -> int:
    temp_int = int(temp_str)
    if temp_int < 0:
        raise ValueError(f"{temp_int}ºC is too cold for plants (min 0ºC)")
    elif temp_int > 40:
        raise ValueError(f"{temp_int}ºC is too hot for plants (max 40ºC)")
    return temp_int


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    for temp in ["25", "abc", "100", "-50"]:
        print(f"Input data is '{temp}'")
        try:
            temperature = input_temperature(temp)
            print(f"Temperature is now {temperature}ºC")
        except ValueError as error:
            print(f"Caught input_temperature error {error}")
        print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
