import sys
import typing


def recover_file(file_name: str) -> None:
    print(f"Acessing file '{sys.argv[1]}'")
    try:
        archive: typing.IO[str] = open(sys.argv[1])
    except OSError  as error:
        print(f"Error opening file '{file_name}': {error}")
        return
    try:
        content = archive.read()
        print("---\n")
        print(content)
        print("---")
    except (OSError, ValueError) as error:
        print(f"Error reading file '{file_name}': {error}")
    finally:
        archive.close()
        print(f"File '{file_name}' closed.")


def main() -> None:
    if (len(sys.argv) != 2):
        print("Usage: ft_ancient_text.py <file>")
        return
    print("=== Cyber Archives Recovery ===")
    recover_file(sys.argv[1])


if __name__    == "__main__":
    main()