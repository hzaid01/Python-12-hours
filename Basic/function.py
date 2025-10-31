# def happy_birthday(name, age=None):
#     print(f"Happy Birthday to You, {name}!")
#     print(f"Happy Birthday to You, {name}!")
#     if age is not None:
#         print(f"Happy {age}th Birthday!")
#     print(f"Happy Birthday to You, {name}!")
# happy_birthday("Zaid", 20)    

# def display_invoice (username, amount, due_date):
#     print(f"Invoice for {username}")
#     print(f"Amount due: ${amount:.2f}")
#     print(f"Due date: {due_date}")

# display_invoice("Zaid", 250.5, "2024-07-01")

def net_price(list_price,discount, tax):
    return list_price * (1 - discount) * (1 + tax)
#print(net_price(500, 0, 0.05))

import time
def count(start, end):
    for i in range(start, end + 1):
        print(i)
        time.sleep(1)
    print("Done!")

count(1, 10)