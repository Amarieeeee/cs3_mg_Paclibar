class Pizza:

    def __init__(self, base_pizza, price, toppings):
        self.base_pizza = base_pizza
        self.price = price
        self.toppings = toppings

    def calculate_total(self):
        self.base_pizza = 10
        self.toppings = self.toppings * 1.50
        self.price = self.base_pizza + self.toppings

    def display_info(self):
        print("Hi your final bill is: $", self.price)

toppings = 5
customer1 = Pizza(toppings, 10)  
customer1.display_info()