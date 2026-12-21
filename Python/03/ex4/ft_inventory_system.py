import sys

INVENTORY = dict[str, int]


def parse_inventory(args: list[str]) -> INVENTORY:
    """Build the inventory from '<item_name>:<quantity>' parameters."""
    inventory: dict[str, int] = {}
    for arg in args:
        try:
            name, quantity_text = arg.split(":")
        except ValueError:
            print(f"Error - Invalid invalid parameter '{arg}'")
            continue
        if name == "":
            print(f"Error - Invalid invalid parameter '{arg}'")
            continue
        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            quantity = int(quantity_text)
        except ValueError as error:
            print(f"Quantity error for '{name}': {error}")
            continue
        if quantity < 0:
            print(f"Quantity error for '{name}': negative quantity")
            continue
        inventory[name] = quantity

    return inventory


def find_extremes(inventory: INVENTORY) -> tuple[str, str]:
    """Return the most and least abundant items (first one wins ties)."""
    most = ""
    least = ""
    for name in inventory.keys():
        if most == "" or inventory[name] > inventory[most]:
            most = name
        if least == "" or inventory[name] < inventory[least]:
            least = name
    return (most, least)


def main() -> None:
    """Analyze the inventory given as command-line parameters."""
    inventory = parse_inventory(sys.argv[1:])
    print("=== Inventory System Analysis ===")
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    total = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")
    for item in inventory.keys():
        if total == 0:
            percentage = 0.0
        else:
            percentage = round(inventory[item] / total * 100, 1)
        print(f"Item {item} represents {percentage}%")
    if len(inventory) > 0:
        most, least = find_extremes(inventory)
        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
