
import random
import datetime
import threading
import asyncio

# Custom Exceptions
class InvalidAmountError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass


# Q1: Basic Class + Constructor
class BankAccount:

    total_accounts = 0
    transaction_count = 0

    def __init__(self, holder, balance):
        if balance < 0:
            raise InvalidAmountError("Invalid initial balance")

        self.account_number = random.randint(1000, 9999)
        self.holder = holder
        self.__balance = balance

        BankAccount.total_accounts += 1

    # Q3: Getter
    def get_balance(self):
        return self.__balance

    # Q3: Setter
    def set_balance(self, balance):
        if balance < 0:
            raise InvalidAmountError("Balance cannot be negative")
        self.__balance = balance

    # Q4: Deposit
    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Amount must be positive")

        self.__balance += amount
        BankAccount.transaction_count += 1
        print(f"Deposited: Rs.{amount}")

    # Q4: Withdrawal
    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Invalid amount")

        if amount > self.__balance:
            raise InsufficientBalanceError("Insufficient balance")

        self.__balance -= amount
        BankAccount.transaction_count += 1
        print(f"Withdrawn: Rs.{amount}")

    # Q4: Transfer
    def transfer(self, other_account, amount):
        if amount <= 0:
            raise InvalidAmountError("Invalid amount")

        if amount > self.__balance:
            raise InsufficientBalanceError("Insufficient balance")

        self.__balance -= amount
        other_account.set_balance(
            other_account.get_balance() + amount
        )

        BankAccount.transaction_count += 1
        print(f"Transferred Rs.{amount} to {other_account.holder}")

    # Q2: Display
    def display_details(self):
        print("\nAccount Number:", self.account_number)
        print("Holder:", self.holder)
        print("Balance:", self.__balance)

    # Q7: Class Method
    @classmethod
    def create_account(cls, holder, balance):
        return cls(holder, balance)

    # Q7: Static Method
    @staticmethod
    def validate_name(name):
        return name.isalpha()

    # Q9: Operator Overloading
    def __add__(self, other):
        return self.get_balance() + other.get_balance()


# Q8: Inheritance
class SavingsAccount(BankAccount):

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Invalid amount")

        if self.get_balance() - amount < 500:
            raise InsufficientBalanceError(
                "Minimum balance of Rs.500 required"
            )

        super().withdraw(amount)


class CurrentAccount(BankAccount):

    def withdraw(self, amount):
        super().withdraw(amount)


# Q5: Container Class
class Bank:

    def __init__(self):
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

    def display_all_accounts(self):
        for account in self.accounts:
            account.display_details()


# Q10: Threading + Lock
lock = threading.Lock()

def process_customer(name):
    with lock:
        BankAccount.transaction_count += 1
        print(f"{name} transaction processed")


# Q9: Asyncio
async def async_transaction(name):
    print(name, "Transaction started")
    await asyncio.sleep(1)
    print(name, "Transaction completed")


async def main():
    await asyncio.gather(
        async_transaction("Sam"),
        async_transaction("Rahul"),
        async_transaction("Aman")
    )


# MAIN PROGRAM
if __name__ == "__main__":

    # Object creation
    bank = Bank()

    acc1 = SavingsAccount.create_account("Sam", 5000)
    acc2 = CurrentAccount("Rahul", 10000)

    # Container
    bank.add_account(acc1)
    bank.add_account(acc2)

    # Business logic
    try:
        acc1.deposit(2000)
        acc1.withdraw(1000)
        acc1.transfer(acc2, 500)

    except (InvalidAmountError,
            InsufficientBalanceError) as e:
        print("Error:", e)

    else:
        print("Transactions successful")

    finally:
        print("Transaction session completed")

    # Display
    bank.display_all_accounts()

    # Operator overloading
    print("\nCombined Balance:", acc1 + acc2)

    # Class variable
    print("Total Accounts:", BankAccount.total_accounts)

    # Module usage
    print("Current Date and Time:", datetime.datetime.now())

    # Threading
    t1 = threading.Thread(
        target=process_customer, args=("Customer 1",)
    )

    t2 = threading.Thread(
        target=process_customer, args=("Customer 2",)
    )

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    # Asyncio
    asyncio.run(main())
