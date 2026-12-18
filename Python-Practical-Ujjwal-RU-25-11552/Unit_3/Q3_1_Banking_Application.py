# Name: Ujjwal Kumar
# Roll No: RU-25-11552
# Unit: 3
# Question No: 3.1

# Multi-account banking application using encapsulation and class methods
class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, opening_balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6-12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number
        self.owner = owner
        self.__balance = float(opening_balance)
        self.history = [("Opening balance", self.__balance)]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return
        self.__balance += amount
        self.history.append(("Deposit", amount))
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.history.append(("Withdrawal", amount))
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid transfer amount or insufficient balance.")
            return
        self.__balance -= amount
        other.__balance += amount
        self.history.append(("Transfer sent", amount, other._account_number))
        other.history.append(("Transfer received", amount, self._account_number))
        print("Transfer successful.")

    def get_balance(self):
        return self.__balance

    @classmethod
    def update_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate

accounts = {}
while True:
    print("\n1.Create account 2.Deposit 3.Withdraw 4.Transfer")
    print("5.Check balance 6.Update interest rate 7.Show history 0.Exit")
    choice = input("Choice: ")
    if choice == "1":
        number = input("6-12 digit account number: ")
        if number in accounts:
            print("Account already exists.")
            continue
        try:
            name = input("Account holder name: ")
            balance = float(input("Opening balance: "))
            accounts[number] = BankAccount(number, name, balance)
            print("Account created.")
        except ValueError as e:
            print("Error:", e)
    elif choice in ("2", "3", "5", "7"):
        number = input("Account number: ")
        account = accounts.get(number)
        if not account:
            print("Account not found.")
            continue
        if choice == "2":
            account.deposit(float(input("Amount: ")))
        elif choice == "3":
            account.withdraw(float(input("Amount: ")))
        elif choice == "5":
            print("Balance:", account.get_balance())
        else:
            print("Transaction history:", account.history)
    elif choice == "4":
        sender = accounts.get(input("Sender account: "))
        receiver = accounts.get(input("Receiver account: "))
        if sender and receiver:
            sender.transfer(receiver, float(input("Amount: ")))
        else:
            print("One or both accounts not found.")
    elif choice == "6":
        BankAccount.update_interest_rate(float(input("New annual interest rate (e.g. 0.05): ")))
        print("Interest rate:", BankAccount.interest_rate)
    elif choice == "0":
        print("Total accounts created:", BankAccount.total_accounts)
        break
    else:
        print("Invalid choice.")
