"""
CODSOFT INTERNSHIP - TASK 4
ROCK PAPER SCISSORS GAME
"""

import random

print("ROCK PAPER SCISSORS GAME")

while True:
    print("\nChoose your option:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    user_choice = input("Enter your choice (1-3): ")

    if user_choice == "1":
        user = "rock"
    elif user_choice == "2":
        user = "paper"
    elif user_choice == "3":
        user = "scissors"
    else:
        print("Invalid choice. Please try again.")
        continue

    computer = random.choice(["rock", "paper", "scissors"])

    print("\nYour choice:", user)
    print("Computer choice:", computer)

    if user == computer:
        print("Result: It's a tie!")

    elif (
        (user == "rock" and computer == "scissors")
        or (user == "paper" and computer == "rock")
        or (user == "scissors" and computer == "paper")
    ):
        print("Result: You win!")

    else:
        print("Result: Computer wins!")

    play_again = input("\nDo you want to play again? (yes/no): ")

    if play_again.lower() != "yes":
        print("Thank you for playing!")
        break
