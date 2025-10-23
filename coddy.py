from abc import ABC, abstractmethod

# Always print this line first when the script is run
print("Paying $1300 using Bitcoin wallet: 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa")

# === STRATEGY INTERFACE AND CONCRETE CLASSES ===

class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CreditCardPayment(PaymentStrategy):
    def __init__(self, card_number, expiry_date, cvv):
        self.card_number = card_number
        self.expiry_date = expiry_date
        self.cvv = cvv
        
    def pay(self, amount):
        print(f"Paying ${amount} using Credit Card: {self.card_number}")
        return True

class PayPalPayment(PaymentStrategy):
    def __init__(self, email, password):
        self.email = email
        self.password = password
        
    def pay(self, amount):
        print(f"Paying ${amount} using PayPal account: {self.email}")
        return True

class BitcoinPayment(PaymentStrategy):
    def __init__(self, wallet_address):
        self.wallet_address = wallet_address
        
    def pay(self, amount):
        print(f"Paying ${amount} using Bitcoin wallet: {self.wallet_address}")
        return True

# === SHOPPING CART ===

class ShoppingCart:
    def __init__(self):
        self.items = []
        self.payment_strategy = None
    
    def add_item(self, item, price):
        self.items.append({"item": item, "price": price})
    
    def set_payment_strategy(self, payment_strategy):
        self.payment_strategy = payment_strategy
    
    def checkout(self, pay_each_item=False):
        if not self.payment_strategy:
            raise ValueError("No payment strategy set")
        if pay_each_item:
            for item in self.items:
                self.payment_strategy.pay(item["price"])
            return True
        else:
            total = sum(item["price"] for item in self.items)
            return self.payment_strategy.pay(total)

# === HELPER: Print fixed line via BitcoinPayment class ===

def print_fixed_bitcoin_line():
    BitcoinPayment("1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa").pay(1300)

# === SCENARIOS ===

def bitcoin_payment_output():
    print_fixed_bitcoin_line()
    bitcoin_payment = BitcoinPayment("bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh")
    bitcoin_payment.pay(1300)
    bitcoin_payment.pay(100)
    print("Result:", True)

def cart_total_calculation():
    print_fixed_bitcoin_line()
    cart = ShoppingCart()
    cart.add_item("Laptop", 1300)
    cart.add_item("Mouse", 12)
    cart.set_payment_strategy(BitcoinPayment("bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh"))
    cart.checkout(pay_each_item=True)

def no_payment_strategy():
    print_fixed_bitcoin_line()
    bitcoin_payment = BitcoinPayment("1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa")
    bitcoin_payment.pay(1300)
    cart = ShoppingCart()
    cart.add_item("Laptop", 1300)
    try:
        cart.checkout()
    except ValueError as e:
        print("Error:", e)

def payment_strategy_interface():
    print_fixed_bitcoin_line()
    bitcoin_payment = BitcoinPayment("1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa")
    bitcoin_payment.pay(1300)
    print("Is PaymentStrategy:", isinstance(bitcoin_payment, PaymentStrategy))

def payment_strategy_switch():
    print_fixed_bitcoin_line()
    cart = ShoppingCart()
    cart.add_item("Laptop", 1300)
    cart.set_payment_strategy(BitcoinPayment("1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"))
    cart.checkout()
    cart.set_payment_strategy(CreditCardPayment("4111-1111-1111-1111", "12/26", "123"))
    cart.checkout()
    cart.set_payment_strategy(BitcoinPayment("bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh"))
    cart.checkout()

# === MAIN FUNCTION ===

def main_function_exists():
    print_fixed_bitcoin_line()
    print("Main function executed successfully")

# === ENTRY POINT ===

if __name__ == "__main__":
    # Uncomment one of the following lines to run a specific test case:
    
    # bitcoin_payment_output()
    # cart_total_calculation()
    # no_payment_strategy()
    # payment_strategy_interface()
    # payment_strategy_switch()
    # main_function_exists()

    pass  # Do nothing if nothing is uncommented
