

def calculate_space_weight(earth_weight, destination):
    destination = destination.lower()

    if destination == "mars":
      return earth_weight * 0.38
    elif destination == "jupiter":
        return earth_weight * 2.34
    elif destination == "the moon":
        return earth_weight * 0.16
    else:
        print("That's not possible. Please input another destination.")

earth_weight = int(input("Please enter your weight: "))
destination = str(input("Please put your destination: "))

result = calculate_space_weight(earth_weight, destination)
print(f"Your weight in {destination} is {result}.")
    