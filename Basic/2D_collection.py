fruits = ["apple", "banana", "cherry"]
vegetables = ["carrot", "lettuce", "spinach"]
meats = ["chicken", "beef", "pork"]
grocery_list = [fruits, vegetables, meats]
#print(grocery_list)
for category in grocery_list:
    #print("Category:")
    for item in category:
        print(item, end=" ")
    print()  # for a new line after each category
