import csv
from stock_item import StockItem
from nav_sys import NavSys

FILENAME = "stock.csv"

def load_from_csv():
    stock_list = []
    try:
        with open(FILENAME, "r", newline="") as file: # reading the file
            reader = csv.DictReader(file)
            for row in reader:
                if row["type"] == "StockItem":
                    stock_list.append(
                        StockItem(row["stock_code"],
                                  int(row["quantity"]),
                                  float(row["price"]))
                    )
                elif row["type"] == "NavSys":
                    stock_list.append(
                        NavSys(row["stock_code"],
                               int(row["quantity"]),
                               float(row["price"]),
                               row["brand"])
                    )
    except FileNotFoundError:
        pass
    return stock_list


def save_to_csv(stock_list):
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["type", "stock_code", "quantity", "price", "brand"])

        for item in stock_list:
            if isinstance(item, NavSys):
                writer.writerow([
                    "NavSys",
                    item.getStockCode(),
                    item.getQuantity(),
                    item.getPriceWithoutVAT(),
                    item.getBrand()
                ])
            else:
                writer.writerow([
                    "StockItem",
                    item.getStockCode(),
                    item.getQuantity(),
                    item.getPriceWithoutVAT(),
                    ""
                ])


# ---------- MENU FUNCTIONS ----------

def display_menu():
    print("\n===== Car Parts & Accessories Shop =====")
    print("1. Add new stock item")
    print("2. Add new navigation system")
    print("3. Increase stock")
    print("4. Sell stock")
    print("5. Update price")
    print("6. Remove item")
    print("7. Exit")


def find_item(stock_list, code):
    for item in stock_list:
        if item.getStockCode() == code:
            return item
    return None


# ---------- MAIN PROGRAM ----------

def main():
    stock_list = load_from_csv()

    while True:
        display_menu()
        choice = input("Enter choice (1-7): ")

        if choice == "1":
            code = input("Stock code: ")
            qty = int(input("Quantity (0-100): "))
            price = float(input("Price (>0): "))

            if 0 <= qty <= 100 and price > 0:
                stock_list.append(StockItem(code, qty, price))
                save_to_csv(stock_list)
                print("Stock item added.")
            else:
                print("Invalid input.")

        elif choice == "2":
            code = input("Stock code: ")
            qty = int(input("Quantity (0-100): "))
            price = float(input("Price (>0): "))
            brand = input("Brand: ")

            if 0 <= qty <= 100 and price > 0:
                stock_list.append(NavSys(code, qty, price, brand))
                save_to_csv(stock_list)
                print("Navigation system added.")
            else:
                print("Invalid input.")

        elif choice == "3":
            code = input("Stock code: ")
            item = find_item(stock_list, code)
            if item:
                amount = int(input("Increase amount: "))
                item.increaseStock(amount)
                save_to_csv(stock_list)
            else:
                print("Item not found.")

        elif choice == "4":
            code = input("Stock code: ")
            item = find_item(stock_list, code)
            if item:
                amount = int(input("Sell amount: "))
                if item.sellStock(amount):
                    save_to_csv(stock_list)
                    print("Stock sold.")
            else:
                print("Item not found.")

        elif choice == "5":
            code = input("Stock code: ")
            item = find_item(stock_list, code)
            if item:
                price = float(input("New price (>0): "))
                if price > 0:
                    item.setPrice(price)
                    save_to_csv(stock_list)
                    print("Price updated.")
            else:
                print("Item not found.")

        elif choice == "6":
            code = input("Stock code: ")
            item = find_item(stock_list, code)
            if item:
                stock_list.remove(item)
                save_to_csv(stock_list)
                print("Item removed.")
            else:
                print("Item not found.")

        elif choice == "7":
            print("Exiting system...")
            break

        else:
            print("Invalid choice.")


main()
