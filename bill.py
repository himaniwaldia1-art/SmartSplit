from datetime import datetime


# =====================================
# CLASS 1: EXPENSE
# =====================================

class Expense:

    def __init__(self, title, amount, category):
        self.title = title
        self.amount = amount
        self.category = category
        self.date = datetime.now().strftime("%Y-%m-%d")

    def display(self):
        print("\nExpense Name:", self.title)
        print("Amount: Rs.", self.amount)
        print("Category:", self.category)
        print("Date:", self.date)

    def save(self):

        with open("expenses.txt", "a") as file:

            file.write(
                f"{self.title}|{self.amount}|"
                f"{self.category}|{self.date}\n"
            )


# =====================================
# CLASS 2: RECEIPT EXPENSE
# INHERITANCE
# =====================================

class ReceiptExpense(Expense):

    def __init__(self, title, amount, category, receipt_name):

        super().__init__(title, amount, category)

        self.receipt_name = receipt_name

    def save(self):

        super().save()

        with open("receipts.txt", "a") as file:

            file.write(
                f"{self.receipt_name}|"
                f"{self.title}|{self.amount}\n"
            )


# =====================================
# CLASS 3: BILL SPLITTER
# =====================================

class BillSplitter:

    def __init__(self, bill_name, total, friends):

        self.bill_name = bill_name
        self.total = total
        self.friends = friends

    def split_equally(self):

        share = self.total / len(self.friends)

        print("\n----- BILL SPLIT -----")

        for friend in self.friends:

            print(friend, "owes Rs.", round(share, 2))

        with open("bills.txt", "a") as file:

            file.write(
                f"{self.bill_name}|{self.total}|"
                f"{','.join(self.friends)}|{share:.2f}\n"
            )


# =====================================
# FUNCTION: ADD EXPENSE
# =====================================

def add_expense():

    try:

        title = input("Enter expense name: ")

        amount = float(input("Enter amount: "))

        if not title.strip() or amount <= 0:
            print("Invalid expense details!")
            return

        category = input("Enter category: ")

        expense = Expense(title, amount, category)

        expense.save()

        expense.display()

        print("\nExpense saved successfully!")

    except ValueError:

        print("Please enter a valid amount!")


# =====================================
# FUNCTION: VIEW EXPENSES
# =====================================

def view_expenses():

    try:

        with open("expenses.txt", "r") as file:

            print("\n----- EXPENSE HISTORY -----")

            records = file.readlines()

            if not records:
                print("No expenses found.")

            for record in records:

                title, amount, category, date = (
                    record.strip().split("|")
                )

                print(
                    title,
                    "| Rs.", amount,
                    "|", category,
                    "|", date
                )

    except FileNotFoundError:

        print("No expense file found.")


# =====================================
# FUNCTION: TOTAL EXPENSE
# =====================================

def total_expenses():

    total = 0

    try:

        with open("expenses.txt", "r") as file:

            for line in file:

                data = line.strip().split("|")

                total += float(data[1])

        print("\nTotal Expenses: Rs.", total)

    except FileNotFoundError:

        print("No expenses available.")

    except (ValueError, IndexError):

        print("Invalid data in expense file.")


# =====================================
# FUNCTION: SPLIT BILL
# =====================================

def split_bill():

    try:

        bill_name = input("Enter bill name: ")

        total = float(input("Enter total bill amount: "))

        if not bill_name.strip() or total <= 0:
            print("Invalid bill details!")
            return

        number = int(input("Enter number of friends: "))

        if number <= 0:
            print("Number of friends must be positive.")
            return

        friends = []

        for i in range(number):

            name = input(f"Enter friend {i+1} name: ")

            if not name.strip():
                print("Friend name cannot be empty.")
                return

            friends.append(name.strip())

        bill = BillSplitter(bill_name, total, friends)

        bill.split_equally()

        print("\nBill saved successfully!")

    except ValueError:

        print("Enter valid numeric values!")


# =====================================
# FUNCTION: RECEIPT EXPENSE
# =====================================

def add_receipt():

    try:

        title = input("Enter receipt expense name: ")

        amount = float(input("Enter receipt amount: "))

        if not title.strip() or amount <= 0:
            print("Invalid receipt details!")
            return

        category = input("Enter category: ")

        receipt_name = input("Enter receipt file name: ")

        receipt = ReceiptExpense(
            title, amount, category, receipt_name
        )

        receipt.save()

        print("Receipt expense saved successfully!")

    except ValueError:

        print("Invalid amount!")


# =====================================
# MAIN MENU
# =====================================

def main():

    while True:

        print("\n================================")
        print("       SMARTSPLIT APP")
        print("================================")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Split Bill")
        print("5. Add Receipt Expense")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            add_expense()

        elif choice == "2":

            view_expenses()

        elif choice == "3":

            total_expenses()

        elif choice == "4":

            split_bill()

        elif choice == "5":

            add_receipt()

        elif choice == "6":

            print("Thank you for using SmartSplit!")

            break

        else:

            print("Invalid choice! Try again.")


# =====================================
# PROGRAM START
# =====================================

if __name__ == "__main__":

    main()
