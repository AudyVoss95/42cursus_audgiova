import os


VARIABLES = ("MATRIX_MODE", "DATABASE_URL", "API_KEY", "LOG_LEVEL",
             "ZION_ENDPOINT")
REQUIRED = ("DATABASE_URL", "API_KEY", "ZION_ENDPOINT")
SECRETS = ("DATABASE_URL", "API_KEY")
MODES = ("development", "production")
DEFAULT_LOG_LEVEL = {"development": "DEBUG", "production": "WARNING"}
HERE = os.path.dirname(os.path.abspath(__file__))


def load_env_files(warnings: list[str]) -> None:
    path = os.path.join(HERE, ".env")
    if not os.path.isfile(path):
        warnings.append("WARNING: no .env file found, "
                        "using the environment and the defaults")
        return
    try:
        from dotenv import load_dotenv
    except ImportError:
        warnings.append("WARNING: python-dotenv is not installed, "
                        ".env was ignored (pip install -r requirements.txt)")
        return
    load_dotenv(path, override=False)


def read_config(shell: dict[str, str],
                warnings: list[str]) -> tuple[dict[str, str], dict[str, str]]:
    config: dict[str, str] = {}
    origin: dict[str, str] = {}

    for name in VARIABLES:
        config[name] = os.environ.get(name, "").strip()
        if config[name] == "":
            origin[name] = "missing"
        elif name in shell:
            origin[name] = "environment"
        else:
            origin[name] = ".env"
    mode = config["MATRIX_MODE"].lower()
    if mode not in MODES:
        if mode != "":
            warnings.append(f"WARNING: unknown MATRIX_MODE '{mode}', "
                            "using 'development'")
        else:
            warnings.append("WARNING: MATRIX_MODE not set, "
                            "using 'development'")
        mode = "development"
        origin["MATRIX_MODE"] = "default"
    config["MATRIX_MODE"] = mode
    if config["LOG_LEVEL"] == "":
        config["LOG_LEVEL"] = DEFAULT_LOG_LEVEL[mode]
        origin["LOG_LEVEL"] = "default"
    config["LOG_LEVEL"] = config["LOG_LEVEL"].upper()
    for name in REQUIRED:
        if config[name] == "":
            warnings.append(f"WARNING: {name} is missing")
    return config, origin


def describe_database(url: str) -> str:
    if url == "":
        return "Not configured (DATABASE_URL missing)"
    for hint in ("sqlite", "localhost", "127.0.0.1"):
        if hint in url:
            return "Connected to local instance"
    return "Connected to remote instance"


def print_config(config: dict[str, str]) -> None:
    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE']}")
    print(f"Database: {describe_database(config['DATABASE_URL'])}")
    if config["API_KEY"] != "":
        print("API Access: Authenticated")
    else:
        print("API Access: Denied (API_KEY missing)")
    print(f"Log Level: {config['LOG_LEVEL']}")
    if config["ZION_ENDPOINT"] != "":
        print("Remote Network: Online")
    else:
        print("Remote Network: Offline (ZION_ENDPOINT missing)")


def check_hardcoded(config: dict[str, str]) -> str:
    try:
        with open(os.path.abspath(__file__), encoding="utf-8") as file:
            source = file.read()
    except OSError:
        return "[WARNING] Could not read oracle.py to look for secrets"
    leaked = []
    for name in SECRETS:
        if len(config[name]) >= 6 and config[name] in source:
            leaked.append(name)
    if len(leaked) > 0:
        return f"[WARNING] Hardcoded secret in oracle.py: {', '.join(leaked)}"
    return "[OK] No hardcoded secrets detected"


def check_gitignore() -> str:
    try:
        with open(os.path.join(HERE, ".gitignore"), encoding="utf-8") as file:
            lines = [line.strip() for line in file]
    except OSError:
        return "[WARNING] No .gitignore found: .env could be committed"
    if ".env" in lines:
        return "[OK] .env file properly ignored by git"
    return "[WARNING] .env is not listed in .gitignore"


def check_overrides(shell: dict[str, str]) -> str:
    replaced = []
    for name, value in shell.items():
        if os.environ.get(name) != value:
            replaced.append(name)
    if len(replaced) > 0:
        return f"[WARNING] .env replaced: {', '.join(replaced)}"
    return "[OK] Production overrides available"


def mask(value: str) -> str:
    return value[:3] + "*" * (len(value) - 3)


def print_mode_details(config: dict[str, str], origin: dict[str, str]) -> None:
    if config["MATRIX_MODE"] == "production":
        print("Production mode: diagnostics hidden, secrets never printed")
        from_shell = [name for name in VARIABLES
                      if origin[name] == "environment"]
        if len(from_shell) == 0:
            from_shell = ["none"]
        print(f"  Overridden by the environment: {', '.join(from_shell)}")
        return
    print("Development mode: verbose diagnostics")
    for name in VARIABLES:
        value = config[name]
        if name in SECRETS:
            value = mask(value)
        if origin[name] == "missing":
            print(f"  {name}: (missing)")
        else:
            print(f"  {name}: {value} (from {origin[name]})")


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...\n")
    shell: dict[str, str] = {}
    for name in VARIABLES:
        if name in os.environ:
            shell[name] = os.environ[name]
    warnings: list[str] = []
    load_env_files(warnings)
    config, origin = read_config(shell, warnings)
    for warning in warnings:
        print(warning)
    if len(warnings) > 0:
        print()
    print_config(config)
    print()
    print("Configuration security check:")
    print(check_hardcoded(config))
    print(check_gitignore())
    print(check_overrides(shell))
    print()
    print_mode_details(config, origin)
    print()
    missing = [name for name in REQUIRED if config[name] == ""]
    if len(missing) > 0:
        print(f"The Oracle cannot see: {', '.join(missing)}")
        print("Copy .env.example to .env (next to oracle.py) "
              "and fill in the values")
    else:
        print("The Oracle sees all configurations")


if __name__ == "__main__":
    main()
