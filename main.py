# ============================================
# EXPENSE TRACKER - A Simple Expense Manager
# ============================================

expenses = []  # List to store all expenses


def display_menu():
    """Display the main menu."""
    print("\n" + "=" * 40)
    print("          EXPENSE TRACKER MENU")
    print("=" * 40)
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. View total expenses")
    print("4. Exit")
    print("=" * 40)


def add_expense():
    """Add a new expense to the tracker."""
    try:
        date = input("Enter date of expense (e.g., 31-05-2026): ").strip()
        if not date:
            print("❌ Date cannot be empty!")
            return

        category = input("Enter category (food/travel/car/book/mobile/laptop): ").strip().lower()
        if not category:
            print("❌ Category cannot be empty!")
            return

        description = input("Enter description/details: ").strip()
        if not description:
            print("❌ Description cannot be empty!")
            return

        amount = float(input("Enter amount spent (in rupees): "))
        if amount <= 0:
            print("❌ Amount must be greater than 0!")
            return

        expense_item = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }
        expenses.append(expense_item)
        print("✓ Expense added successfully!\n")

    except ValueError:
        print("❌ Invalid amount! Please enter a valid number.\n")
    except Exception as e:
        print(f"❌ An error occurred: {e}\n")


def view_all_expenses():
    """Display all recorded expenses."""
    if len(expenses) == 0:
        print("❌ No expenses recorded yet!\n")
        return

    print("\n" + "=" * 80)
    print("                        ALL YOUR EXPENSES")
    print("=" * 80)
    print(f"{'S.No':<6} {'Date':<15} {'Category':<15} {'Description':<25} {'Amount':<10}")
    print("-" * 80)

    total = 0
    for index, expense in enumerate(expenses, 1):
        print(f"{index:<6} {expense['date']:<15} {expense['category']:<15} "
              f"{expense['description']:<25} ₹{expense['amount']:<9.2f}")
        total += expense['amount']

    print("-" * 80)
    print(f"{'Total:':<62} ₹{total:.2f}")
    print("=" * 80 + "\n")


def view_total_expenses():
    """Display the total amount spent."""
    if len(expenses) == 0:
        print("❌ No expenses recorded yet!\n")
        return

    total = sum(expense['amount'] for expense in expenses)
    print("\n" + "=" * 40)
    print(f"  Total Money Spent: ₹{total:.2f}")
    print("=" * 40 + "\n")


def main():
    """Main function to run the expense tracker."""
    print("\n" + "=" * 40)
    print("   WELCOME TO EXPENSE TRACKER 💰")
    print("=" * 40 + "\n")

    while True:
        try:
            display_menu()
            choice = input("Enter your choice (1-4): ").strip()

            if choice == '1':
                add_expense()
            elif choice == '2':
                view_all_expenses()
            elif choice == '3':
                view_total_expenses()
            elif choice == '4':
                print("\n" + "=" * 40)
                print("Thank you for using Expense Tracker! 👋")
                print("=" * 40 + "\n")
                break
            else:
                print("❌ Invalid choice! Please enter 1, 2, 3, or 4.\n")

        except KeyboardInterrupt:
            print("\n\n❌ Program interrupted by user.")
            break
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}\n")


if __name__ == "__main__":
    main()