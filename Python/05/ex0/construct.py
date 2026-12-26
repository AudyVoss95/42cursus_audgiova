import os
import site
import sys


def in_virtual_env() -> bool:
    return sys.prefix != sys.base_prefix


def site_packages(prefix: str) -> str:
    for path in site.getsitepackages([prefix]):
        if path.endswith("site-packages"):
            return path
    return os.path.join(prefix, "site-package")


def report_open() -> None:
    print("LABORATORY STATUS: You are working in the open\n")
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print("\nWARNING: You are in the global environment!")
    print("Every reagent you install here leaks into the whole system")
    print(f"\nGlobal reagent instalation path: "
          f"\n{site_packages(sys.base_prefix)}")
    print("\nTo seal the laboratory, run:")
    print("python3 -m venv lab_env")
    print("source lab_env/bin/activate # On Unix")
    print("lab_env\\Scripts\\activate # On Windows\n")
    print("Then run this program again.")


def report_sealed() -> None:
    env_path = sys.prefix
    print("LABORATORY STATUS: The laboratory is sealed")
    print(f"\nCurrent Python: {sys.executable}")
    print(f"Virtual Environment: {env_path}")
    print("\nSUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting")
    print("the global system.\n")
    print(f"Reagent installation path:\n {site_packages(env_path)}")
    print(f"Global reagent path, left outside the seal:"
          f"\n {site_packages(sys.base_prefix)}")


def main() -> None:
    if in_virtual_env():
        report_sealed()
    else:
        report_open()


if __name__ == "__main__":
    main()
