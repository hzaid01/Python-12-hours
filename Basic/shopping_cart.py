item = input("What item would you like to buy?: ")
price = float(input("What is the price of the item?: "))
quantity = int(input("How many of this item would you like to buy?: "))
total = price * quantity
print (f"The total cost for {quantity} x {item}(s) is: ${total:.2f}")