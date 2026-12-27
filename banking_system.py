
class BankAccount:

    def __init__(self, account_holder, account_number):
        self.account_holder = account_holder
        self.account_number = account_number
        self.__balance = 0.0
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        self.__balance += amount
        self.transactions.append(f"Deposited: Rs.{amount:.2f}")
        print("Deposit successful!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be greater than zero!")
        elif amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            self.transactions.append(f"Withdrawn: Rs.{amount:.2f}")
            print("Withdrawal successful!")

    def check_balance(self):
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print(f"Available Balance: Rs.{self.__balance:.2f}")

    def transaction_history(self):
        print("\nTransaction History:")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for transaction in self.transactions:
                print(transaction)


class Bank:

    def __init__(self):
        self.accounts = {}

    def create_account(self, name, account_number):
        if account_number in self.accounts:
            print("Account number already exists!")
            return

        self.accounts[account_number] = BankAccount(name, account_number)
        print("Account created successfully!")

    def get_account(self, account_number):
        account = self.accounts.get(account_number)

        if account is None:
            print("Account not found!")
        
        return account


def get_amount():
    try:
        return float(input("Enter amount: "))
    except ValueError:
        print("Please enter a valid number!")
        return None


def main():

    bank = Bank()

    print("===== PYTHON BANKING MANAGEMENT SYSTEM =====")

    while True:
        print("\n1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Transaction History")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter account holder name: ").strip()
            account_number = input("Enter account number: ").strip()

            if name and account_number:
                bank.create_account(name, account_number)
            else:
                print("Name and account number cannot be empty!")

        elif choice in ["2", "3", "4", "5"]:
            account_number = input("Enter account number: ").strip()
            account = bank.get_account(account_number)

            if account is None:
                continue

            if choice == "2":
                amount = get_amount()
                if amount is not None:
                    account.deposit(amount)

            elif choice == "3":
                amount = get_amount()
                if amount is not None:
                    account.withdraw(amount)

            elif choice == "4":
                account.check_balance()

            elif choice == "5":
                account.transaction_history()

        elif choice == "6":
            print("Thank you for using our banking system!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
