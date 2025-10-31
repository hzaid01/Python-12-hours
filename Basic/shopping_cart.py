foods = []
prices = []
total = 0.0
while True:
    food = input("Enter food item (or 'q' to finish): ")
    if food.lower() == 'q':
        break
    price = float(input(f"Enter price for {food}: "))
    foods.append(food)
    prices.append(price)
    total += price
print("Shopping Cart:")
for i in range(len(foods)):
    print(f"{foods[i]}: ${prices[i]:.2f}")
print(f"Total: ${total:.2f}")