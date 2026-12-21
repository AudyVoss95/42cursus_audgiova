import sys
import typing


def secure_archive(file_name: str, action: str = "read", content: str = "") -> tuple[bool, str]:
    try:
        if action == "read":
            with open(file_name) as archive:
                return (True, archive.read())
        if action == "write":
            with open(file_name, "w") as archive:
                archive.write(content)
            return (True, "Content successfully written to file")
        return(False, f"Unknown action '{action}'")
    except (OSError, ValueError) as error:
        return (False, str(error))


def main() -> None:
    print("=== Cyber Archives Security ===\n")
    print("Using 'secure_arquive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print("\n Using 'secure_arquive' to read from a inaccessible file:")
    print(secure_archive("/etc/shadow"))
    print("\nUsing 'secure_archive' to write previous content to a new file:")
    success, content = secure_archive("../ancient_fragment.txt")
    print("\nUsing 'secure_archive' to wirote prvious content to a new file:")
    if success:
        print(secure_archive("new_fragment.txt", "write", content))
    else:
        print("Nothin to write, the previous read failed.")


if __name__ == "__main__":
    main()
