"""
CODSOFT PYTHON INTERNSHIP
TASK 4 - ROCK PAPER SCISSORS GAME
"""

import random

print("=" * 40)
print("       ROCK PAPER SCISSORS GAME")
print("=" * 40)

choices = ["rock", "paper", "scissors"]

user_choice = input(
    "\nEnter your choice (rock/paper/scissors): "
).lower().strip()

if user_choice not in choices:
    print("Invalid choice! Please enter rock, paper, or scissors.")

else:
    computer_choice = random.choice(choices)

    print("\nYour choice     :", user_choice)
    print("Computer choice :", computer_choice)

    if user_choice == computer_choice:
        print("\nResult: It's a tie!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("\nResult: You win!")

    else:
        print("\nResult: Computer wins!")

print("\nThank you for playing!")
