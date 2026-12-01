
class Account:
    def __init__(self, account_number, account_holder, amount):
        if amount < 0:
            raise ValueError("Initial balance cannot be negative.")

        self.amount = amount
        self.account_number = account_number
        self.account_holder = account_holder

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        self.amount += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        if amount > self.amount:
            raise ValueError("Insufficient funds.")

        self.amount -= amount

    def display_balance(self):
        print(f"Account: {self.account_number}")
        print(f"Holder: {self.account_holder}")
        print(f"Balance: {self.amount}")


class SavingsAccount(Account):
    def __init__(self, account_holder, amount):
        super().__init__("SAV101", account_holder, amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")

        if self.amount - amount < 500:
            raise ValueError("Minimum balance of 500 required.")

        super().withdraw(amount)


acc = SavingsAccount("Sam", 5000)

try:
    acc.deposit(2000)
    acc.withdraw(3000)
    acc.display_balance()

    acc.withdraw(4000)

except ValueError as e:
    print("Transaction failed:", e)

finally:
    print("Transaction attempt finished.")
