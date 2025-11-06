from abc import ABC, abstractmethod

# Bad example -> violates Dependency Inversion Principle
class BankOperation(ABC):
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def request_loan(self, amount):
        pass

    @abstractmethod
    def calculate_interest(self, amount):
        pass


class RetailBank(BankOperation):
    def deposit(self, amount):
        print(f"Invested {amount}")

    def withdraw(self, amount):
        print(f"Withdrawn {amount}")

    def request_loan(self, amount):
        print(f"Loan of {amount} requsted")

    def calculate_interest(self, amount):
        print(f"Interest calculated for retail: {amount} * 0.01")

class InvestmentBank(BankOperation):
    def deposit(self, amount):
        print(f"Invested {amount}")

    def withdraw(self, amount):
        print(f"Withdrawn {amount}")

    def request_loan(self, amount):
        print("Investment banks don't issue loans!")

    def calculate_interest(self, amount):
        print(f"Interest calculated for investment: {amount} * 0.04")



# Best Practice
class AccountService(ABC):
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

class LoanService(ABC):
    @abstractmethod
    def request_loan(self, amount):
        pass

class InterestService(ABC):
    @abstractmethod
    def calculate_interest(self, amount):
        pass

class RetailBank(AccountService, LoanService, InterestService):
    def deposit(self, amount):
        print(f"Invested {amount}")

    def withdraw(self, amount):
        print(f"Withdrawn {amount}")

    def request_loan(self, amount):
        print(f"Loan of {amount} requsted")

    def calculate_interest(self):
        print(f"Interest calculated for retail")

class InvestmentBank(AccountService, InterestService):
    def deposit(self, amount):
        print(f"Invested {amount}")

    def withdraw(self, amount):
        print(f"Withdrawn {amount}")

    def calculate_interest(self):
        print(f"Interest calculated for investment")



retail_bank = RetailBank()
retail_bank.deposit(100)
retail_bank.withdraw(20)
retail_bank.request_loan(17000)
retail_bank.calculate_interest()

investment_bank = InvestmentBank()
investment_bank.deposit(99)
investment_bank.withdraw(9)
investment_bank.calculate_interest()


