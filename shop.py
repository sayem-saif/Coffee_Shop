from datetime import datetime

GST_RATE = 0.05

customers = set()
item_sales = {}
sales_by_hour = {}

drinks = {
    "Latte": [13, 30],
    "Espresso": [7, 40],
    "Cappuccino": [10, 25],
    "Americano": [9, 20],
    "Black Coffee": [8, 35],
    "Cold Coffee": [12, 25],
    "Green Tea": [4, 50],
    "Black Tea": [5, 50]
}

food = {
    "Burger": [19, 30],
    "Pizza": [20, 25],
    "Sandwich": [12, 30],
    "Naan": [8, 60],
    "Paneer Butter Masala": [45, 20],
    "Dal Makhni": [40, 25],
    "Chicken Biryani": [50, 20],
    "Mutton Biryani": [65, 15]
}


def yes_no_input(msg):
    while True:
        c = input(msg).strip().lower()
        if c in ("y", "yes"):
            return True
        if c in ("n", "no"):
            return False
        print("Enter y/n or yes/no")


def show_menu(menu):
    items = list(menu.items())
    for i, (name, data) in enumerate(items, 1):
        print(f"{i}. {name} - ${data[0]} (Stock {data[1]})")
    return items


def recommend():
    if item_sales:
        best = max(item_sales, key=item_sales.get)
        print(f"Suggestion: Our bestseller is {best}")


def take_order(menu, cart):
    while True:
        print()
        items = show_menu(menu)
        recommend()

        try:
            choice = int(input("Enter item number: "))
            if not 1 <= choice <= len(items):
                print("Invalid choice")
                continue
        except:
            print("Enter a valid number")
            continue

        name, data = items[choice - 1]
        price, stock = data

        try:
            qty = int(input("Quantity: "))
            if qty <= 0 or qty > stock:
                print("Invalid quantity")
                continue
        except:
            print("Enter a number")
            continue

        menu[name][1] -= qty
        cart.append((name, qty, price))
        item_sales[name] = item_sales.get(name, 0) + qty

        if not yes_no_input("Add more items here? (y/n): "):
            break


def calculate_total(cart):
    return sum(q * p for _, q, p in cart)


def apply_discounts(total):
    discount = 0
    hour = datetime.now().hour

    if 15 <= hour <= 17:
        discount += total * 0.10

    if yes_no_input("Student or member? (y/n): "):
        discount += total * 0.05

    final = (total - discount) * (1 + GST_RATE)
    return final, discount


def payment(total):
    print("\nPayment Method")
    print("1. Cash")
    print("2. UPI")
    print("3. Card")

    try:
        mode = int(input("Select payment option: "))
    except:
        print("Invalid input")
        return

    if mode == 1:
        paid = float(input("Cash given: "))
        print(f"Change returned: ${paid - total:.2f}")
    elif mode in (2, 3):
        print("Payment successful")
    else:
        print("Invalid payment method")


print("Welcome to Smart Coffee Shop ☕")

while True:
    name = input("\nCustomer name: ").strip()

    if name in customers:
        print("Welcome back! 😊")
    else:
        customers.add(name)

    cart = []

    while True:
        print("\n1. Drinks")
        print("2. Food")
        print("3. Checkout")

        choice = input("Choose option: ")

        if choice == "1":
            take_order(drinks, cart)
        elif choice == "2":
            take_order(food, cart)
        elif choice == "3":
            break
        else:
            print("Invalid option")

    if not cart:
        print("No items ordered.")
        if not yes_no_input("Next customer? (y/n): "):
            break
        continue

    hour = datetime.now().hour
    sales_by_hour[hour] = sales_by_hour.get(hour, 0) + 1

    total = calculate_total(cart)
    final_bill, discount = apply_discounts(total)

    print("\n--- BILL SUMMARY ---")
    for name_i, q, p in cart:
        print(f"{name_i} x {q} = ${q * p}")

    print(f"Discount: ${discount:.2f}")
    print(f"GST: {GST_RATE * 100}%")
    print(f"Final Bill: ${final_bill:.2f}")

    payment(final_bill)

    if not yes_no_input("\nNext customer? (y/n): "):
        break


print("\n--- END OF DAY REPORT ---")

if sales_by_hour:
    peak = max(sales_by_hour, key=sales_by_hour.get)
    print(f"Peak Hour: {peak}:00")

if item_sales:
    best = max(item_sales, key=item_sales.get)
    print(f"Best Seller: {best}")
