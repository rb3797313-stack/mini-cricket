
import random

score = 0

print("Welcome to Mini Cricket!")

for i in range(6):
    user = int(input("Choose a number (1-6): "))
    computer = random.randint(1, 6)

    print("Computer:", computer)

    if user == computer:
        print("OUT!")
        break
    else:
        score += user

print("Your Final Score:", score)
print("Game Over!")
