questions = ("Who developed Python? ",
             "What year was Python created? ",)
options = (("Guido van Rossum", "Elon Musk", "Bill Gates"),
           ("1989", "1991", "2000"))
answers = ("Guido van Rossum", "1991")
guesses = []
score = 0
question_num = 0
for question in questions:
    print("-------------------------")
    print(question)
    for i in options[question_num]:
        print(i)
    guess = input("Enter your answer: ")
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!")
    else:
        print("WRONG!")
        print("The correct answer was:", answers[question_num])
    question_num += 1
print("-------------------------")
print("RESULTS")
print("-------------------------")
print("Answers:", end=" ")
for i in answers:
    print(i, end=" ")   
print()
print("Guesses:", end=" ")
for i in guesses:
    print(i, end=" ")    
print()