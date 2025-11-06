from math import pi
from abc import ABC, abstractmethod

# class Rect:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area_of(self):
#         return self.width * self.height

# class Circle:
#     def __init__(self, radius):
#         self.radius = radius

#     def area_of(self):
#         return self.radius ** 2 * pi

# def total_area(shapes):
#     sum = 0
#     for el in shapes:
#         sum += el.area_of()
#     return sum

# if __name__ == '__main__':
#     shapes = [Rect(10, 10), Circle(5), Rect(4, 5), Rect(3, 3), Circle(3)]
#     area = total_area(shapes)
#     print(area)


# _________________________________________
# # Example 2
# # By using an abstract class Payment and creating concrete classes CreditCardPayment and PayPalPayment, 
# # we ensure that the PaymentProcessor class does not need to change when new payment types are introduced. 
# # This approach allows the system to be easily extended with new payment methods without modifying existing code, 
# # thus reducing the risk of introducing bugs.
# class Payment(ABC):
#     @abstractmethod
#     def process(self, amount):
#         pass

# class CreditCardPayment(Payment):
#     def process(self, amount):
#         print(f"Processing credit card payment of {amount}")

# class PayPalPayment(Payment):
#     def process(self, amount):
#         print(f"Processing paypal payment of {amount}")

# class PaymentProcessor():
#     def process_payment(self, payment: Payment, amount):
#         payment.process(amount)

# credit_card_payment = CreditCardPayment()
# paypal_payment = PayPalPayment()

# payment_processor = PaymentProcessor()
# payment_processor.process_payment(credit_card_payment, 1200)
# payment_processor.process_payment(paypal_payment, 999)

# _________________________________________

# Bad Example -> violates the Open-Closed Principle
class InterestCalculator:
    def calculate(self, account_type, balance):
        if account_type == "saving":
            return balance * 0.03
        elif account_type == "premium":
            return balance * 0.05
        elif account_type == "investment":
            return balance * 0.07 + 100  # бонус
        else:
            return 0

# Best Practice -> in according with open-closed principe
class Account(ABC):
    def __init__(self, balance):
        self.balance = balance

    @abstractmethod
    def get_balance(self):
        pass

    @abstractmethod
    def interest(self):
        pass

class CurrentAcount(Account):
    def get_balance(self):
        print(f"Current Account Balance is {self.balance}")
    def interest(self):
        return self.balance * 0.01

class SavingAcount(Account):
    def get_balance(self):
        print(f"Saving Account Balance is {self.balance}")
    def interest(self):
        return self.balance * 0.04

class CreditAcount(Account):
    def get_balance(self):
        print(f"Credit Account Balance is {self.balance}")
    def interest(self):
        return 0

class Interest():
    def calculate_interest(self, account: Account):
        return account.interest()
    
current_account = CurrentAcount(12000)
saving_account = SavingAcount(12000)
credit_account = CreditAcount(12000)

interest = Interest()
print(interest.calculate_interest(current_account))
print(interest.calculate_interest(saving_account))
print(interest.calculate_interest(credit_account))




