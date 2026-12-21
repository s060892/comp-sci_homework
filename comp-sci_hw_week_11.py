
from abc import ABC, abstractmethod
from datetime import datetime

class Transaction:
    next_id = 1

    def __init__(self, amount, transaction_type, description=""):
        self.transaction_id = Transaction.next_id
        Transaction.next_id = Transaction.next_id + 1

        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.amount = amount
        self.type = transaction_type
        self.description = description

    def show(self):
        if self.description != "":
            return (
                str(self.transaction_id) + " - " + self.timestamp + " - "
                + self.type + " - $" + str(self.amount)
                + " - " + self.description
            )
        else:
            return (
                str(self.transaction_id) + " - " + self.timestamp + " - "
                + self.type + " - $" + str(self.amount)
            )


class AppConfig:

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self, "default_interest_rate"):
            self.default_interest_rate = 0.02


class BankAccount(ABC):
    bank_name = "IB Global Bank"
    total_accounts = 0

    def __init__(self, holder_name, account_number, starting_balance=0):
        if starting_balance < 0:
            print("Starting balance cannot be negative.")
            raise ValueError("Starting balance cannot be negative.")

        self.holder_name = holder_name
        self.account_number = account_number
        self._balance = starting_balance
        self._transactions = []
        self._observers = []

        if starting_balance > 0:
            transaction = Transaction(
                starting_balance, "STARTING_BALANCE", "Starting balance"
            )
            self._transactions.append(transaction)

        BankAccount.total_accounts = BankAccount.total_accounts + 1

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be more than zero.")
            return False

        self._balance = self._balance + amount
        transaction = Transaction(amount, "DEPOSIT", "Deposit")
        self._transactions.append(transaction)
        self.notify_observers("DEPOSIT", amount)
        return True

    @abstractmethod
    def withdraw(self, amount):
        pass

    def add_observer(self, observer):
        self._observers.append(observer)

    def remove_observer(self, observer):
        if observer in self._observers:
            self._observers.remove(observer)

    def notify_observers(self, event, amount):
        for observer in self._observers:
            observer.update(self, event, amount)

    def get_balance(self):
        return self._balance

    def show_details(self):
        return (
            str(self.account_number) + " | " + self.holder_name
            + " | Balance: $" + str(round(self._balance, 2))
        )

    def get_transactions(self):
        return self._transactions

    def get_transaction_history(self):
        return self._transactions

    def print_transaction_history(self):
        print("Transaction history for " + str(self.account_number) + ":")

        if len(self._transactions) == 0:
            print("No transactions.")
        else:
            for transaction in self._transactions:
                print(transaction.show())

    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts


class SavingsAccount(BankAccount):
    def __init__(
        self, holder_name, account_number, starting_balance=0, interest_rate=None
    ):
        super().__init__(holder_name, account_number, starting_balance)
        if interest_rate is None:
            interest_rate = AppConfig().default_interest_rate
        self.interest_rate = interest_rate

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be more than zero.")
            return False

        if amount > self._balance:
            print("Savings account: not enough money.")
            return False

        self._balance = self._balance - amount
        transaction = Transaction(amount, "WITHDRAWAL", "Withdrawal")
        self._transactions.append(transaction)
        self.notify_observers("WITHDRAWAL", amount)
        return True

    def apply_interest(self):
        interest = self._balance * self.interest_rate
        self._balance = self._balance + interest
        transaction = Transaction(
            round(interest, 2), "INTEREST", "Interest added"
        )
        self._transactions.append(transaction)
        self.notify_observers("INTEREST", interest)
        return interest


class CurrentAccount(BankAccount):
    def __init__(
        self, holder_name, account_number, starting_balance=0, overdraft_limit=500
    ):
        super().__init__(holder_name, account_number, starting_balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be more than zero.")
            return False

        if self._balance - amount < -self.overdraft_limit:
            print("Current account: overdraft limit would be exceeded.")
            return False

        self._balance = self._balance - amount
        transaction = Transaction(amount, "WITHDRAWAL", "Withdrawal")
        self._transactions.append(transaction)
        self.notify_observers("WITHDRAWAL", amount)
        return True


class LargeWithdrawalNotifier:
    def __init__(self, limit):
        self.limit = limit

    def update(self, account, event, amount):
        if event == "WITHDRAWAL" and amount >= self.limit:
            print(
                "Alert: large withdrawal of $" + str(amount)
                + " from account " + str(account.account_number)
            )


class LowBalanceNotifier:
    def __init__(self, minimum_balance):
        self.minimum_balance = minimum_balance

    def update(self, account, event, amount):
        if account.get_balance() < self.minimum_balance:
            print(
                "Alert: account " + str(account.account_number)
                + " has a low balance of $" + str(account.get_balance())
            )


class AccountFactory:
    def create_account(
        self, account_type, holder_name, account_number,
        starting_balance=0, extra_setting=None
    ):
        if account_type == "savings":
            if extra_setting is None:
                return SavingsAccount(
                    holder_name, account_number, starting_balance
                )
            return SavingsAccount(
                holder_name, account_number, starting_balance, extra_setting
            )
        elif account_type == "current":
            if extra_setting is None:
                return CurrentAccount(
                    holder_name, account_number, starting_balance
                )
            return CurrentAccount(
                holder_name, account_number, starting_balance, extra_setting
            )
        else:
            raise ValueError("Unknown account type: " + str(account_type))


class Bank:
    def __init__(self, name="IB Global Bank"):
        self.name = name
        self.accounts = []

    def add_account(self, account):
        if not isinstance(account, BankAccount):
            print("Only BankAccount objects can be added.")
            return False

        if self.find_account(account.account_number) is not None:
            print("That account number is already in the bank.")
            return False

        self.accounts.append(account)
        return True

    def find_account(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None

    def total_funds(self):
        total = 0
        for account in self.accounts:
            total = total + account.get_balance()
        return total

    def print_all_accounts(self):
        for account in self.accounts:
            print(account.show_details())


    def transfer(self, from_account_number, to_account_number, amount):
        if amount <= 0:
            print("Transfer amount must be positive.")
            return False

        if from_account_number == to_account_number:
            print("Source and destination accounts must be different.")
            return False

        source = self.find_account(from_account_number)
        destination = self.find_account(to_account_number)

        if source is None:
            print("The source account was not found.")
            return False

        if destination is None:
            print("The destination account was not found.")
            return False


        if amount > source.get_balance() and isinstance(source, SavingsAccount):
            print("Transfer failed: not enough money.")
            return False

        if isinstance(source, CurrentAccount):
            if source.get_balance() - amount < -source.overdraft_limit:
                print("Transfer failed: overdraft limit would be exceeded.")
                return False

        old_source_balance = source.get_balance()

        if source.withdraw(amount) == False:
            return False

        if destination.deposit(amount) == False:
            print("Transfer failed: destination deposit could not be completed.")
            source._balance = old_source_balance
            source._transactions.pop()
            return False

        source._transactions.pop()
        destination._transactions.pop()

        out_transaction = Transaction(
            amount,
            "TRANSFER_OUT",
            "Transfer to " + str(destination.account_number)
        )
        source._transactions.append(out_transaction)

        in_transaction = Transaction(
            amount,
            "TRANSFER_IN",
            "Transfer from " + str(source.account_number)
        )
        destination._transactions.append(in_transaction)

        print(
            "Transferred $" + str(amount) + " from "
            + str(source.account_number) + " to "
            + str(destination.account_number) + "."
        )
        return True

def main():
    bank = Bank("My Bank")

    account1 = SavingsAccount("Alice Smith", "SAV-001", 500)
    account2 = CurrentAccount("Bob Jones", "CUR-001", 100, 200)
    account3 = SavingsAccount("Charlie Brown", "SAV-002", 50)

    bank.add_account(account1)
    bank.add_account(account2)
    bank.add_account(account3)

    print("Valid transfer:")
    bank.transfer("SAV-001", "CUR-001", 125)

    print("\nInvalid negative transfer:")
    bank.transfer("SAV-001", "CUR-001", -20)

    print("\nInvalid transfer with no enough funds:")
    bank.transfer("SAV-002", "SAV-001", 999)

    print("\nInvalid unknown account transfer:")
    bank.transfer("SAV-001", "NOT-FOUND", 20)

    print("\nFinal balances:")
    bank.print_all_accounts()
    print("Total funds: $" + str(bank.total_funds()))

    print("\nTransaction histories:")
    for account in bank.accounts:
        account.print_transaction_history()


    independent = CurrentAccount("Sam Smith", "CUR-002", 300, 100)
    independent.deposit(25)
    print("")
    print("\nIndependent account:")
    print(independent.show_details())
    print("Balance: $" + str(independent.get_balance()))
    for item in independent.get_transaction_history():
        print(item.show())

def show_design_pattern_examples():


    config1 = AppConfig()
    config2 = AppConfig()
    print("One shared configuration:", config1 is config2)
    print("Default interest rate:", config1.default_interest_rate)


    factory = AccountFactory()
    account = factory.create_account(
        "savings", "Taylor Green", "SAV-010", 150
    )

    account.add_observer(LargeWithdrawalNotifier(100))
    account.add_observer(LowBalanceNotifier(75))
    account.withdraw(100)


if __name__ == "__main__":
    main()
    show_design_pattern_examples()
