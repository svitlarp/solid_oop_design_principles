# Bad Example -> violates the Single Responsability Principle
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def log_transaction(selfm, message):
        print(f"[Log] {message}")

    def send_notification(self, message):
        print(f"[Email] {message}")


# Best practice
class BankAccount:
    def __init__(self, balance, logger, notifier):
        self.balance = balance
        self.logger = logger
        self.notifier = notifier

    def get_balance(self):
        return self.balance

    def deposit(self, amount):
        self.balance += amount
        self.logger.log(f"Deposited {amount}")
        self.notifier.notify(f"You deposited {amount}")

    def withdraw(self, amount):
        self.balance -= amount
        self.logger.log(f"Withdrawn {amount}")
        self.notifier.notify("You withdrew {amount}")

class TransactionLogger:
    def log(selfm, message):
        print(f"[Log] {message}")

class EmailNotifier:
    def notify(self, message):
        print(f"[Email] {message}")



logger = TransactionLogger()
notifier = EmailNotifier()
account = BankAccount(100, logger=logger, notifier=notifier)
print(account.get_balance())
account.deposit(300)
print(account.get_balance())
account.withdraw(500)
print(account.get_balance())