# 1. data setup
questions = ("What is the capital of France?",
             "Which planet is known as the Red Planet?",
             "What is the largest ocean on Earth?")

options = (("A. Paris", "B. London", "C. Berlin", "D. Rome"),
           ("A. Earth", "B. Mars", "C. Jupiter", "D. Venus"),
           ("A. Atlantic", "B. Indian", "C. Arctic", "D. Pacific"))

answers = ("A", "B", "D")
guesses = []
score = 0

# 2. The Game Loop
for i in range(len(questions)):
    print("----------------------")
    print(questions[i])
    for option in options[i]:
        print(option)

    guess = input("Enter (A, B, C, or D): ").upper()
    guesses.append(guess)

    if guess == answers[i]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[i]} is the correct answer")

# 3. Final Results
print("----------------------")
print("       RESULTS        ")
print("----------------------")

print("Answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("Guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

final_score = int(score / len(questions) * 100)
print(f"Your score is: {final_score}%")