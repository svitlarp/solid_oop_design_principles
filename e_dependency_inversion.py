from abc import ABC, abstractmethod

# Bad example -> violates Dependency Inversion Principle
class PayPalPaymentProcessor:
    def process_payment(self, amount):
        print(f"Processed ${amount} via PayPal")

class BankService:
    def make_payment(self, amount):
        processor = PayPalPaymentProcessor()  # ! dependency
        processor.process_payment(amount)



# Best Practice
# Abstract class
class PaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass

# Concrete realisations
class PayPalPaymentProcessor:
    def process_payment(self, amount):
        print(f"Processed ${amount} via PayPal")

class StripePaymentProcessor:
    def process_payment(self, amount):
        print(f"Processed ${amount} via Stripe")

# High-level Modul
class BankService:
    def __init__(self, payment_processor: PaymentProcessor):
        self.payment_processor = payment_processor  

    def make_payment(self, amount):
        self.payment_processor.process_payment(amount)


paypal_processor = PayPalPaymentProcessor()
stripe_processor = StripePaymentProcessor()
bank_service_stripe = BankService(stripe_processor)
bank_service_stripe.make_payment(100)
bank_service_paypal = BankService(paypal_processor)
bank_service_paypal.make_payment(9)



# processor1 = PayPalPaymentProcessor() 
# bank_service = BankService()
# bank_service.make_payment(processor1)
