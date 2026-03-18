import json
import os
from datetime import datetime

DATA_FILE = "budget.json"

def load():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            return json.load(f)
    return {"transactions": []}

def save(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def add_transaction(data, type_, amount, category, note=""):
    data["transactions"].append({
        "type": type_,
        "amount": float(amount),
        "category": category,
        "note": note,
        "date": datetime.now().strftime("%Y-%m-%d")
    })
    save(data)
    print(f"Added: {type_} ${amount} ({category})")

def show_summary(data):
    transactions = data["transactions"]
    if not transactions:
        print("No transactions yet.")
        return

    income   = sum(t["amount"] for t in transactions if t["type"] == "income")
    expenses = sum(t["amount"] for t in transactions if t["type"] == "expense")
    balance  = income - expenses

    print("
" + "=" * 40)
    print("BUDGET SUMMARY")
    print("=" * 40)
    print(f"Total Income  : ${income:,.2f}")
    print(f"Total Expenses: ${expenses:,.2f}")
    print(f"Balance       : ${balance:,.2f}")
    print()

    # By category
    categories = {}
    for t in transactions:
        cat = t["category"]
        categories[cat] = categories.get(cat, 0) + t["amount"]

    print("By Category:")
    for cat, amount in sorted(categories.items(), key=lambda x: -x[1]):
        print(f"  {cat:<20} ${amount:,.2f}")
    print()

def show_history(data):
    transactions = data["transactions"]
    if not transactions:
        print("No transactions yet.")
        return
    print("
Transaction History:")
    print("-" * 60)
    for t in transactions[-10:]:
        sign = "+" if t["type"] == "income" else "-"
        print(f"  {t['date']}  {sign}${t['amount']:>8.2f}  {t['category']:<15} {t['note']}")

def main():
    data = load()
    while True:
        print("
Budget Tracker")
        print("1) Add Income")
        print("2) Add Expense")
        print("3) Summary")
        print("4) History")
        print("5) Quit")
        choice = input("> ").strip()

        if choice == "1":
            amount   = input("Amount: $")
            category = input("Category (e.g. Salary, Freelance): ")
            note     = input("Note (optional): ")
            add_transaction(data, "income", amount, category, note)
        elif choice == "2":
            amount   = input("Amount: $")
            category = input("Category (e.g. Food, Rent, Transport): ")
            note     = input("Note (optional): ")
            add_transaction(data, "expense", amount, category, note)
        elif choice == "3":
            show_summary(data)
        elif choice == "4":
            show_history(data)
        elif choice == "5":
            break

if __name__ == "__main__":
    main()
