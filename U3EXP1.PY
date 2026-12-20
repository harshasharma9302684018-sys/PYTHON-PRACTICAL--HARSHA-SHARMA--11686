
# Unit 3 - Question 3.1
# Program: Multi-Account Banking Application
# Name: Harsha Sharma
# Enrollment No.: RU-25-11686

class BankAccount:

    # Class variables
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, name, balance=0):
        self._account_number = account_number  # Protected
        self.name = name
        self.__balance = balance                # Private
        self.transaction_history = []

        BankAccount.total_accounts += 1
        self.transaction_history.append(
            f"Account created with balance Rs. {balance:.2f}"
        )

    # Getter for private balance
    def get_balance(self):
        return self.__balance

    # Deposit money
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False

        self.__balance += amount
        self.transaction_history.append(
            f"Deposited Rs. {amount:.2f}"
        )

        print("Amount deposited successfully.")
        return True

    # Withdraw money with overdraft protection
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False

        if amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")
            return False

        self.__balance -= amount
        self.transaction_history.append(
            f"Withdrawn Rs. {amount:.2f}"
        )

        print("Amount withdrawn successfully.")
        return True

    # Transfer money between two account objects
    def transfer(self, receiver, amount):
        if not isinstance(receiver, BankAccount):
            print("Invalid receiver account.")
            return False

        if receiver is self:
            print("Cannot transfer money to the same account.")
            return False

        if amount <= 0:
            print("Transfer amount must be positive.")
            return False

        if amount > self.__balance:
            print("Insufficient balance for transfer.")
            return False

        self.__balance -= amount
        receiver.__balance += amount

        self.transaction_history.append(
            f"Transferred Rs. {amount:.2f} "
            f"to {receiver._account_number}"
        )

        receiver.transaction_history.append(
            f"Received Rs. {amount:.2f} "
            f"from {self._account_number}"
        )

        print("Transfer completed successfully.")
        return True

    # Class method to update bank interest rate
    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            print("Interest rate cannot be negative.")
            return

        cls.interest_rate = new_rate
        print("Bank interest rate updated successfully.")

    # Static method to validate account number
    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and 8 <= len(account_number) <= 12

    # Display account details
    def display_details(self):
        print("\n----- ACCOUNT DETAILS -----")
        print("Account Number:", self._account_number)
        print("Account Holder:", self.name)
        print("Available Balance: Rs.", round(self.__balance, 2))
        print("Bank Interest Rate:", BankAccount.interest_rate, "%")

    # Display transaction history
    def show_history(self):
        print("\n----- TRANSACTION HISTORY -----")

        if not self.transaction_history:
            print("No transactions available.")
        else:
            for transaction in self.transaction_history:
                print("-", transaction)


# ---------------- MAIN BANKING APPLICATION ----------------

accounts = {}

while True:

    print("\n========== BANKING SYSTEM ==========")
    print("1. Create New Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Check Account Details")
    print("6. View Transaction History")
    print("7. Update Bank Interest Rate")
    print("8. Display Total Accounts")
    print("0. Exit")

    choice = input("Enter your choice: ")

    # Create account
    if choice == "1":

        account_number = input("Enter 8-12 digit account number: ")

        if not BankAccount.validate_account_number(account_number):
            print("Invalid account number.")
            continue

        if account_number in accounts:
            print("Account already exists.")
            continue

        name = input("Enter account holder name: ")

        try:
            balance = float(input("Enter opening balance: "))

            if balance < 0:
                print("Opening balance cannot be negative.")
                continue

            account = BankAccount(account_number, name, balance)
            accounts[account_number] = account

            print("Account created successfully!")

        except ValueError:
            print("Please enter a valid amount.")

    # Deposit
    elif choice == "2":

        account_number = input("Enter account number: ")

        if account_number not in accounts:
            print("Account not found.")
            continue

        try:
            amount = float(input("Enter deposit amount: "))
            accounts[account_number].deposit(amount)

        except ValueError:
            print("Enter a valid amount.")

    # Withdraw
    elif choice == "3":

        account_number = input("Enter account number: ")

        if account_number not in accounts:
            print("Account not found.")
            continue

        try:
            amount = float(input("Enter withdrawal amount: "))
            accounts[account_number].withdraw(amount)

        except ValueError:
            print("Enter a valid amount.")

    # Transfer
    elif choice == "4":

        sender_number = input("Enter sender account number: ")
        receiver_number = input("Enter receiver account number: ")

        if sender_number not in accounts:
            print("Sender account not found.")
            continue

        if receiver_number not in accounts:
            print("Receiver account not found.")
            continue

        try:
            amount = float(input("Enter transfer amount: "))

            accounts[sender_number].transfer(
                accounts[receiver_number], amount
            )

        except ValueError:
            print("Enter a valid amount.")

    # Account details
    elif choice == "5":

        account_number = input("Enter account number: ")

        if account_number in accounts:
            accounts[account_number].display_details()
        else:
            print("Account not found.")

    # Transaction history
    elif choice == "6":

        account_number = input("Enter account number: ")

        if account_number in accounts:
            accounts[account_number].show_history()
        else:
            print("Account not found.")

    # Update interest rate
    elif choice == "7":

        try:
            rate = float(input("Enter new interest rate (%): "))
            BankAccount.update_interest_rate(rate)

        except ValueError:
            print("Enter a valid interest rate.")

    # Total accounts
    elif choice == "8":

        print("Total Accounts Created:", BankAccount.total_accounts)

    # Exit
    elif choice == "0":

        print("\nThank you for using our Banking System!")
        print("Total Accounts:", BankAccount.total_accounts)
        break

    else:
        print("Invalid choice. Please try again.")
