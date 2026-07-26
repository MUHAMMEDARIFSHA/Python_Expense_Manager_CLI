from expense import Expense


def main():
    print("Running the expense tracker")
    expense_file_path = "expense.csv"

    # Get the expense
    expense = get_user_expense()

    # Write the expense to the file
    save_expense_to_file(expense, expense_file_path)

    # Summarize the expense
    summarize_expense(expense_file_path)


def get_user_expense():
    print("Get user expense")
    expense_name = input("Enter expense name: ")
    expense_amount = float(input("Enter expense amount: "))
    # print(
    #     f"You have entered Expense name ==> {expense_name}, Expense amount ==> {expense_amount}"
    # )

    expense_categories = ["🍔 Food", "🏠 Home", "💼 Work", "🎉 Fun", "📦 Misc"]

    while True:
        print("Select the category: ")
        for i, category_name in enumerate(expense_categories):
            print(f" {i+1}. {category_name} ")

        value_range = f"1 - {len(expense_categories)}"
        selected_index = int(input(f"Select a category number {value_range}: ")) - 1

        if selected_index in range(len(expense_categories)):
            selected_catergory = expense_categories[selected_index]
            new_expense = Expense(
                name=expense_name, category=selected_catergory, amount=expense_amount
            )
            return new_expense
        else:
            print(f"Invalid category. Please selecet again!!")


def save_expense_to_file(expense: Expense, expense_file_path):
    print(f"Save user expense {expense} to {expense_file_path}")
    with open(expense_file_path, "a", encoding="utf-8") as f:
        f.write(f"{expense.name},{expense.amount},{expense.category}\n")


def summarize_expense(expense_file_path):
    print("Summarize user expense")
    expenses = []
    with open(expense_file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        for line in lines:
            expense_name, expense_amount, expense_category = line.strip().split(",")
            line_expense = Expense(
                name=expense_name,
                amount=float(expense_amount),
                category=expense_category,
            )
            expenses.append(line_expense)

    amount_by_category = {}
    for expense in expenses:
        key = expense.category
        if key in amount_by_category:
            amount_by_category[key] += expense.amount
        else:
            amount_by_category[key] = expense.amount
    print("Expense by category:")
    for key, amount in amount_by_category.items():
        print(f"  {key}: ₹{amount}")
        
    total_spent = sum([ex.amount for ex in expenses])
    print(f"Your total expense ==> ₹{total_spent}")


if __name__ == "__main__":
    main()
