dice = []
total = 0
num_of_dice = int(input("Enter the number of dice to roll: "))
for die in range (num_of_dice):
    import random
    #roll = random.randint(1, 6)
    dice.append(random.randint(1, 6))

for die in dice:
    total += die
print(f"total: {total}")        