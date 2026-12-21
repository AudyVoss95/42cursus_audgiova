import sys
import typing


def report_error(message: str) -> None:
    sys.stderr.write(f"[STDERR]{message}\n")
    sys.stderr.flush()


def recover_file(file_name: str) -> str | None:
    print(f"Acessing file '{file_name}'")
    try:
        archive: typing.IO[str] = open(file_name)
    except OSError as error:
        report_error(f"Error opening file '{file_name}': {error}")
        return None
    content = None
    try:
        content = archive.read()
        print("---\n")
        print(content)
        print("---")
    except (OSError, ValueError) as error:
        report_error(f"Error reading file '{file_name}': {error}")
    finally:
        archive.close()
        print(f"File '{file_name}' closed.")
    return content


def transform_data(content: str) -> str:
    new_content: str = ""
    for line in content.splitlines():
        new_content += line + "#\n"
    return new_content


def save_file(file_name: str, content: str) -> None:
    print(f"Saving data to '{file_name}'")
    try:
        archive: typing.IO[str] = open(file_name, "w")
    except (OSError, ValueError) as error:
        report_error(f"Error opening file '{file_name}': {error}")
        print("Data not saved.")
        return
    try:
        archive.write(content)
        print(f"Data saved in file '{file_name}'")
    except (OSError, ValueError) as error:
        report_error(f"Error writing file '{file_name}': {error}")
        print("Data not saved.")
    finally:
        archive.close()
        print(f"File '{file_name}' closed.")


def ask_file_name() -> str:
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    line = sys.stdin.readline()
    if line == "":
        print()
    return line.rstrip("\r\n")


def main() -> None:
    if (len(sys.argv) != 2):
        report_error("Usage: ft_archive_creation.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    content = recover_file(sys.argv[1])
    if content is None:
        return
    print("\nTransform data:")
    new_content = transform_data(content)
    print("---\n")
    print(new_content)
    print("---")
    file_name = ask_file_name()
    if file_name == "":
        print("Not saving data")
        return
    save_file(file_name, new_content)


if __name__ == "__main__":
    main()
