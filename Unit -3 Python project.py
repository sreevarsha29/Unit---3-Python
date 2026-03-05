import random
print("Welcome to Snake Water Gun Game")
print("Rules:")
print("Snake drinks Water")
print("Water damages Gun")
print("Gun kills Snake")

choices = ["snake", "water", "gun"]
user_score = 0
computer_score = 0
rounds = 5

for i in range(1, rounds + 1):
    print("\nRound", i)
    user = input("Enter snake, water, or gun: ").lower()

    if user not in choices:
        print("Invalid choice. Round skipped.")
        continue
    computer = random.choice(choices)
    print("Computer chose:", computer)

    if user == computer:
        print("This round is a tie.")

    elif (user == "snake" and computer == "water") or \
         (user == "water" and computer == "gun") or \
         (user == "gun" and computer == "snake"):
        print("You win this round.")
        user_score += 1

    else:

        print("Computer wins this round.")

        computer_score += 1

print("\nFinal Score")
print("You:", user_score)
print("Computer:", computer_score)

if user_score > computer_score:
    print("You won the game.")

elif computer_score > user_score:
    print("Computer won the game.")

else:
    print("The game is a tie.")
