def find_item(inventory, name):
    normalized_name = name.strip().casefold()
    for item in inventory:
        if item["name"].casefold() == normalized_name:
            return item
    return None


def add_item(inventory):
    name = input("Enter the name of the item: ")
    name = name.strip()
    if not name:
        print("Item name cannot be empty.")
        return
    if find_item(inventory, name) is not None:
        print(f"{name} is already in the inventory.")
        return

    try:
        price = float(input("Enter the price of the item: "))
        quantity = int(input("Enter the quantity of the item: "))
    except ValueError:
        print("Invalid input. Please enter a valid price and quantity.")
        return

    if price < 0 or quantity < 0:
        print("Price and quantity cannot be negative.")
        return

    inventory.append({"name": name, "price": price, "quantity": quantity})
    print(f"{name} has been added to the inventory.")


def remove_item(inventory):
    name = input("Enter the name of the item to remove: ")
    item = find_item(inventory, name)
    if item is None:
        print(f"{name} is not in the inventory.")
        return
    inventory.remove(item)
    print(f"{name} has been removed from the inventory.")


def update_item(inventory):
    name = input("Enter the name of the item to update: ")
    item = find_item(inventory, name)
    if item is None:
        print(f"{name} is not in the inventory.")
        return

    try:
        price = float(input("Enter the new price of the item: "))
        quantity = int(input("Enter the new quantity of the item: "))
    except ValueError:
        print("Invalid input. Please enter a valid price and quantity.")
        return

    if price < 0 or quantity < 0:
        print("Price and quantity cannot be negative.")
        return

    item["price"] = price
    item["quantity"] = quantity
    print(f"{name} has been updated in the inventory.")


def search_item(inventory):
    name = input("Enter the name of the item to search for: ")
    item = find_item(inventory, name)
    if item is None:
        print(f"{name} is not in the inventory.")
        return
    print(f"{item['name']} is in the inventory with a price of ${item['price']} and a quantity of {item['quantity']}.")


def view_inventory(inventory):
    if not inventory:
        print("The inventory is empty.")
        return

    print("Current Inventory:")
    for item in inventory:
        print(f" - {item['name']}: ${item['price']} (Quantity: {item['quantity']})")


def calculate_total_value(inventory):
    return sum(item["price"] * item["quantity"] for item in inventory)


def exit_program():
    print("Exiting...")


def main():
    inventory = [
        {"name": "Keyboard", "price": 1500, "quantity": 5},
        {"name": "Mouse", "price": 700, "quantity": 10},
        {"name": "Monitor", "price": 12000, "quantity": 3}
    ]

    while True:
        choice = input("Input 1 to add an item\n2 to remove an item\n3 to update an item\n4 to search for an item\n5 to view the inventory\n6 to calculate the total value\n7 to exit: ")

        if choice == "1":
            add_item(inventory)
        elif choice == "2":
            remove_item(inventory)
        elif choice == "3":
            update_item(inventory)
        elif choice == "4":
            search_item(inventory)
        elif choice == "5":
            view_inventory(inventory)
        elif choice == "6":
            total_value = calculate_total_value(inventory)
            print(f"The total value of the inventory is: ${total_value}")
        elif choice == "7":
            exit_program()
            return
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
