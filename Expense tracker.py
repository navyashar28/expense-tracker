import csv
import os

FILE = "expenses.csv"

def add_expense():
    item = input("What did you spend on? ")
    try:
        amount = float(input("How much (₹)? "))
    except ValueError:
        print("Please type a number, like 50")
        return
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([item, amount])
    print("Saved!")

def show_expenses():
    if not os.path.exists(FILE):
        print("No expenses yet.")
        return
    total = 0
    with open(FILE, newline="", encoding="utf-8") as f:
        for item, amount in csv.reader(f):
            print(f"{item}: ₹{float(amount):.2f}")
            total += float(amount)
    print(f"Total: ₹{total:.2f}")

while True:
    choice = input("\n1. Add  2. Show  3. Quit: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        break
    else:
        print("Choose 1, 2 or 3")
