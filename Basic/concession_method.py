menu = {
    "Burgers": 5.99,
    "Fries": 2.99,
    "Soda": 1.49,
    "Salad": 4.49,
    "Pizza": 8.99
}
cart = [] 
total = 0.0
print("Welcome to the Food Court!")
for key,value in menu.items():
    print(f"{key:10}: ${value:.2f}")
print("Please enter the items you want to order (type 'done' to finish):")  
while True:
    item = input("Item: ")
    if item.lower() == 'q':
        break
    elif item in menu:
        cart.append(item)
        total += menu[item]
        print(f"{item} added to cart. Current total: ${total:.2f}")
    else:
        print("Item not found in menu. Please try again.")
print("\nYour Order Summary:")
for item in cart:
    print(f"- {item}: ${menu[item]:.2f}")
print(f"Total Amount Due: ${total:.2f}")
print("Thank you for dining with us!")