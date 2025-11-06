"""
Inventory System Module
This program manages inventory items, tracks stock, and logs updates securely.
"""

import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Sample stock data
stock_data = {
    "apple": 30,
    "banana": 20,
    "orange": 15,
}


def remove_item(item_name):
    """Remove an item from stock data if it exists."""
    try:
        del stock_data[item_name]
        logging.info("Item '%s' removed successfully.", item_name)
    except KeyError:
        logging.warning("Item '%s' not found in stock.", item_name)


def update_stock(item_name, quantity):
    """Update stock for an item."""
    if not isinstance(quantity, int) or quantity < 0:
        logging.error("Invalid quantity! Must be a positive integer.")
        return

    stock_data[item_name] = quantity
    logging.info("Stock updated: %s → %d", item_name, quantity)


def print_data():
    """Display current stock information."""
    logging.info("Current Stock Data:")
    for item, qty in stock_data.items():
        print(f"Item: {item}, Quantity: {qty}")


def add_item():
    """Add a new item to the stock."""
    item = input("Enter item name: ").strip()
    if not item:
        logging.error("Item name cannot be empty.")
        return

    try:
        quantity = int(input("Enter quantity: "))
    except ValueError:
        logging.error("Quantity must be an integer.")
        return

    update_stock(item, quantity)
    logging.info("New item added: %s → %d", item, quantity)


if __name__ == "__main__":
    logging.info("Inventory system started successfully.")
    print_data()

    choice = input(
        "Do you want to add or remove an item? (add/remove): "
    ).strip().lower()

    if choice == "add":
        add_item()
    elif choice == "remove":
        item_to_remove = input("Enter item name to remove: ").strip()
        remove_item(item_to_remove)
    else:
        logging.info("No changes made to inventory.")

    print_data()
    logging.info("Program ended successfully.")
