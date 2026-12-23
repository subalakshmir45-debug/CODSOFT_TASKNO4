
"""
CODSOFT PYTHON INTERNSHIP
TASK 4 - ROCK PAPER SCISSORS GAME
"""

import random

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0
tie_score = 0

print("=" * 40)
print("       ROCK PAPER SCISSORS GAME")
print("=" * 40)

print("Instructions:")
print("1. Choose Rock, Paper, or Scissors.")
print("2. Rock beats Scissors.")
print("3. Scissors beats Paper.")
print("4. Paper beats Rock.")

while True:

    user_choice = input(
        "\nEnter your choice (rock/paper/scissors): "
    ).lower().strip()

    if user_choice not in choices:
        print("Invalid choice! Please try again.")
        continue

    computer_choice = random.choice(choices)

    print("\nYour choice     :", user_choice)
    print("Computer choice :", computer_choice)

    if user_choice == computer_choice:
        print("Result: It's a tie!")
        tie_score += 1

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("Result: You win!")
        user_score += 1

    else:
        print("Result: Computer wins!")
        computer_score += 1

    print("\n===== SCORE BOARD =====")
    print("Your Score     :", user_score)
    print("Computer Score :", computer_score)
    print("Ties           :", tie_score)

    play_again = input(
        "\nDo you want to play another round? (yes/no): "
    ).lower().strip()

    if play_again != "yes":
        break

print("\n===== FINAL SCORE =====")
print("Your Score     :", user_score)
print("Computer Score :", computer_score)
print("Ties           :", tie_score)

print("\nThank you for playing!")

