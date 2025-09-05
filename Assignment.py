# Parent class
class Smartphone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.__price = price   # encapsulation (private attribute)

    def get_price(self):   # getter for encapsulation
        return self.__price

    def set_price(self, new_price):   # setter for encapsulation
        if new_price > 0:
            self.__price = new_price
        else:
            print("Price must be positive!")

    def make_call(self, number):
        print(f"Calling {number} from {self.model}...")

    def send_message(self, number, message):
        print(f"Sending message to {number}: {message}")


# Child class (Inheritance)
class Smartwatch(Smartphone):
    def __init__(self, brand, model, price, strap_type):
        # call parent constructor
        super().__init__(brand, model, price)
        self.strap_type = strap_type

    # Polymorphism: redefining make_call method
    def make_call(self, number):
        print(f"Making a quick call to {number} from smartwatch {self.model}!")

    def track_steps(self, steps):
        print(f"{self.model} tracked {steps} steps today.")


# Creating objects
phone1 = Smartphone("Apple", "iPhone 15", 1200)
watch1 = Smartwatch("Samsung", "Galaxy Watch 6", 500, "Leather")

# Testing Smartphone
print(phone1.brand, phone1.model)
phone1.make_call("08012345678")
phone1.send_message("08012345678", "Hello from iPhone!")
print("Phone price:", phone1.get_price())

# Testing Smartwatch
print(watch1.brand, watch1.model, watch1.strap_type)
watch1.make_call("08123456789")   # Polymorphism in action
watch1.track_steps(8500)
print("Watch price:", watch1.get_price())
