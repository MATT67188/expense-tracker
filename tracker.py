# tracker.py - Installment 6: every job a function
# Made by: Matthew Anthony Gagap


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("  EXPENSE TRACKER")
    print("=" * 40)


def print_menu():
    """Print the menu choices."""
    print("1. Add expense")
    print("2. View expenses")
    print("3. Show total")
    print("4. Quit")


def print_footer(name):
    """Print the closing footer with the author's name."""
    print("-" * 40)
    print(f"Made by: {name}  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax for a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return the size message for one expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for one expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print("  " + size_message(amount))


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    number = 1
    for record in expenses:
        print(f"  {number}. {record['item']} ({record['category']}):\t${record['amount']}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and the budget verdict."""
    count = len(expenses)
    subtotal = 0
    for record in expenses:
        subtotal += record["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${grand_total}")
    if grand_total > budget:
        print(f"  Over budget by ${grand_total - budget}!")
    elif grand_total > budget * 0.9:
        print(f"  Careful: only ${budget - grand_total} left.")
    else:
        print(f"  Within budget. ${budget - grand_total} left.")


def main():
    """Run the whole tracker."""
    print_banner()
    expenses = []
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer("Matthew Anthony Gagap")
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
