from abc import ABC, abstractmethod


class AbstractAccount(ABC):


    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def get_balance(self):
        pass

    @abstractmethod
    def show_details(self):
        pass


class BankAccount(AbstractAccount):


    bank_name = "IB Global Bank"
    total_accounts = 0

    def __init__(self, holder_name, account_number, starting_balance=0):

        if starting_balance < 0:
            raise ValueError("Starting balance cannot be negative.")

        self.holder_name = holder_name
        self.account_number = account_number
        self._balance = starting_balance
        self.transactions = []

        if starting_balance > 0:
            self.transactions.append("Starting balance: $" + str(starting_balance))

        BankAccount.total_accounts += 1

    def deposit(self, amount):

        if amount <= 0:
            print("Deposit must be more than zero.")
            return False

        self._balance += amount
        self.transactions.append("Deposited $" + str(amount))
        return True

    def withdraw(self, amount):

        if amount <= 0:
            print("Withdrawal must be more than zero.")
            return False

        if amount > self._balance:
            print("Not enough money in the account.")
            return False

        self._balance -= amount
        self.transactions.append("Withdrew $" + str(amount))
        return True

    def _record_withdrawal(self, amount):

        self._balance -= amount
        self.transactions.append("Withdrew $" + str(amount))

    def get_balance(self):
        return self._balance

    def show_details(self):
        return f"{self.account_number} | {self.holder_name} | Balance: ${self._balance:.2f}"

    def get_transaction_history(self):
        return self.transactions

    @classmethod
    def get_total_accounts(cls):
        return BankAccount.total_accounts


class SavingsAccount(BankAccount):

    def __init__(
        self, holder_name, account_number, starting_balance=0, interest_rate=0.02
    ):

        super().__init__(holder_name, account_number, starting_balance)
        self.interest_rate = interest_rate

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be more than zero.")
            return False
        if amount > self._balance:
            print("Savings account: not enough money.")
            return False

        self._record_withdrawal(amount)
        return True

    def apply_interest(self):
        interest = self._balance * self.interest_rate
        self._balance += interest
        self.transactions.append("Interest added: $" + str(round(interest, 2)))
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

        self._record_withdrawal(amount)
        return True


def main():

    accounts = [
        SavingsAccount("Alice Smith", "SAV-001", 500, 0.03),
        CurrentAccount("Bob Jones", "CUR-001", 100, 200),
        SavingsAccount("Charlie Brown", "SAV-002", 50),
    ]


    amounts = [600, 250, 25]
    for account, amount in zip(accounts, amounts):
        print("\nTrying to withdraw $" + str(amount) + " from " + account.account_number)
        successful = account.withdraw(amount)
        if successful:
            print("Withdrawal accepted.")
        else:
            print("Withdrawal rejected.")
        print("Balance: $" + str(account.get_balance()))



    deposit_amounts(accounts[0], [10, 5])
    deposit_amounts(accounts[1], 20)

    accounts[0].apply_interest()

    print("\nFinal account details:")
    for account in accounts:
        print(account.show_details())


def deposit_amounts(account, amounts):

    if isinstance(amounts, list):
        for amount in amounts:
            account.deposit(amount)
    else:
        account.deposit(amounts)


if __name__ == "__main__":
    main()
