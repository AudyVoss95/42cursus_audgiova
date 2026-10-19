import sys
from dataclasses import dataclass

def main() -> None:
    # 1. Validação dos argumentos da linha de comandos ⚙️
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt", file=sys.stderr)
        sys.exit(1)

    config_path = sys.argv[1]
    # Próximo passo: ler e analisar o arquivo config_path 📄
    try:
        with open(config_path, "r", encoding="utf-8") as f:
         lines = f.readlines()
    except OSError as e:
        print(f"Error opening configuration file: {e}", file=sys.stderr)
        sys.exit(1)

@dataclass
class MazeConfig:
    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool
    
def parse_coordinate(value: str) -> tuple[int, int]:
    try:
        parts = value.split(",")
        if len(parts) != 2:
            raise ValueError("Deve conter exatamente duas coordenadas separadas por vírgula.")
        
        x = int(parts[0].strip())
        y = int(parts[1].strip())
        return (x, y)
    except ValueError as e:
        print(f"Erro ao processar coordenada '{value}': {e}")
        # Aqui podemos repassar o erro ou encerrar com sys.exit(1)
        sys.exit(1)

def parse_bool(value: str) -> bool:
    cleaned = value.strip().lower()
    if cleaned == "true":
        return True
    elif cleaned == "false":
        return False
    else:
        raise ValueError(
            f"Valor booleano inválido: '{value}'. Esperado 'True' ou 'False'."
        )
