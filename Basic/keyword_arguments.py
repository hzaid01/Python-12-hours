# def hello(Greeting, title, name):
#     print(f"{Greeting}, {title} {name}!")

# hello("Hello", "Mr.", "Zaid")
# hello("Hi", name="Zaid", title="Mr.")


# def add(*args):
#     total = 0
#     for num in args:
#         total += num
#     return total
# print(add(1, 2, 3, 4, 5))
    
def print_address(**kwargs):
    for value in kwargs.values():
        print(value)

print_address(name="Zaid", street="123 Main St", city="Anytown", state="CA", zip="12345")

