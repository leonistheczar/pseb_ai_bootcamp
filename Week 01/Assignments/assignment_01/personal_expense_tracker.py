from datetime import datetime
import math


EXPENSES_FILE = "expenses.txt"


def valid_date(date_text):
    try:
        parsed_date = datetime.strptime(date_text, "%Y-%m-%d")
        return parsed_date.strftime("%Y-%m-%d") == date_text
    except ValueError:
        return False


def add_expense():
    date_text = input("Date (YYYY-MM-DD): ").strip()
    if valid_date(date_text) == False:
        print("Invalid date. Enter a real date in YYYY-MM-DD format.")
        return False

    category = input("Category: ").strip()
    if category == "":
        print("Category cannot be empty.")
        return False
    if "|" in category:
        print("Category cannot contain the | character.")
        return False

    amount_text = input("Amount: ").strip()
    try:
        amount = float(amount_text)
    except ValueError:
        print("Invalid amount. Enter a positive number.")
        return False

    if math.isfinite(amount) == False or amount <= 0:
        print("Invalid amount. Enter a positive number.")
        return False

    try:
        with open(EXPENSES_FILE, "a", encoding="utf-8") as file:
            file.write(date_text + "|" + category + "|" + format(amount, ".2f") + "\n")
    except OSError:
        print("Could not save the expense to " + EXPENSES_FILE + ".")
        return False

    return category


def load_expenses():
    expenses = []

    try:
        with open(EXPENSES_FILE, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, 1):
                parts = line.strip().split("|")

                if len(parts) != 3:
                    print("Warning: skipping malformed line " + str(line_number) + ".")
                else:
                    date_text = parts[0].strip()
                    category = parts[1].strip()

                    try:
                        amount = float(parts[2].strip())
                    except ValueError:
                        amount = 0

                    if valid_date(date_text) == False:
                        print("Warning: skipping invalid date on line " + str(line_number) + ".")
                    elif category == "":
                        print("Warning: skipping empty category on line " + str(line_number) + ".")
                    elif math.isfinite(amount) == False or amount <= 0:
                        print("Warning: skipping invalid amount on line " + str(line_number) + ".")
                    else:
                        expense = {
                            "date": date_text,
                            "category": category,
                            "amount": amount,
                        }
                        expenses.append(expense)
    except FileNotFoundError:
        return []
    except OSError:
        print("Could not read " + EXPENSES_FILE + ".")
        return []

    return expenses


def category_total(expenses, category):
    total = 0
    for expense in expenses:
        if expense["category"].lower() == category.strip().lower():
            total = total + expense["amount"]
    return total


def main():
    while True:
        print("\nPersonal Expense Tracker")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Category total")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            added_category = add_expense()
            if added_category:
                saved_expenses = load_expenses()
                print("Expense saved and loaded from the file.")
                print("Saved expense records: " + str(len(saved_expenses)))
                saved_total = category_total(saved_expenses, added_category)
                print(added_category + " total after reload: Rs. " + format(saved_total, ".2f"))
        elif choice == "2":
            expenses = load_expenses()
            if len(expenses) == 0:
                print("No valid expenses found.")
            else:
                for expense in expenses:
                    print(
                        expense["date"] + " | " + expense["category"] + " | Rs. "
                        + format(expense["amount"], ".2f")
                    )
        elif choice == "3":
            category = input("Category to total: ").strip()
            if category == "":
                print("Category cannot be empty.")
            else:
                total = category_total(load_expenses(), category)
                print(category + " total: Rs. " + format(total, ".2f"))
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid menu option. Choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()

