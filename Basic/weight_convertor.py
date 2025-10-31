weight = float(input("Enter weight: "))
unit = input("Enter unit (kg/lb): ")

if unit == "kg":
    converted = weight * 2.20462
    print(f"{weight} kg is equal to {converted} lb")
elif unit == "lb":
    converted = weight / 2.20462
    print(f"{weight} lb is equal to {converted} kg")
else:
    print("Invalid unit")