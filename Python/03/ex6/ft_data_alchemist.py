import random


def main() -> None:
    print("=== Game Data Alchemist ===\n")
    players = ["Alice", "bob", "Charlie", "dylan", "Emma", "Gregory",
               "john", "kevin", "Liam"]
    print(f"Initial list of players: {players}")
    all_capitalize = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {all_capitalize}")
    only_capitalized = [name for name in players if name == name.capitalize()]
    print(f"New list of capitalized names only: {only_capitalized}")
    players_score = {name: random.randint(1, 1000) for name in all_capitalize}
    print(f"\nScore dict: {players_score}")
    avg = round(sum(players_score.values()) / len(players_score), 2)
    print(f"Score average is {avg}")
    high_scores = {name: score for name, score in players_score.items()
                   if score > avg}
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
