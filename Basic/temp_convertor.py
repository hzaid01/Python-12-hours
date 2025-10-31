unit = input("Enter unit (C/F): ")
temperature = float(input("Enter temperature: "))
if unit == "C" or unit == "c":
    converted = (temperature * 9/5) + 32
    print(f"{temperature} C is equal to {converted} F")
elif unit == "F" or unit == "f":
    converted = (temperature - 32) * 5/9
    print(f"{temperature} F is equal to {converted} C")