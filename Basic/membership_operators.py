word = "Apple"
letter = input("Guess the word: ")
if letter in word:
    print(f"You guessed a correct {letter}")
else:
    print(f"Sorry, wrong {letter}")

