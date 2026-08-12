def calculate_total(topping_count):
    base_price = 10.00
    topping_price = 1.50
    final_price = base_price + (topping_count * topping_price)
    return final_price

in_stock_toppings = ["pepperoni", "mushroom", "extra cheese"]

print("Hellooooo!! Welcome to the Pizza Shop. Base cheese pizza costs $10.00. Toppings such as pepperoni, mushrooms, and extra cheese cost $1.50 each. If you are done with ordering your pizza, type 'done'.")

topping_count = 0

while True:
    user_choice = input("Please enter a topping and then type done when you're finished: ")

    if user_choice == "done":
        break
    elif user_choice in in_stock_toppings:
        topping_count += 1
        print(f"Great choice! Added {user_choice}!! Current topping count is {topping_count}.")
    else:
        print("That's not really in our menu.")

final_bill = calculate_total(topping_count)
print(f"Your bill is: ${final_bill: 2f}.")