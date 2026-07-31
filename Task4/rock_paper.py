import random

def get_computer_choice():
    """Randomly select rock, paper, or scissors for the computer."""
    return random.choice(["rock", "paper", "scissors"])

def get_user_choice():
    """Prompt the user until they enter a valid choice."""
    valid_choices = ["rock", "paper", "scissors"]
    while True:
        choice = input("Choose rock, paper, or scissors: ").strip().lower()
        if choice in valid_choices:
            return choice
        print("Invalid choice. Please type rock, paper, or scissors.")

def determine_winner(user_choice, computer_choice):
    """
    Return 'tie', 'user', or 'computer' depending on who wins.
    Rock beats Scissors, Scissors beats Paper, Paper beats Rock.
    """
    if user_choice == computer_choice:
        return "tie"

    beats = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    if beats[user_choice] == computer_choice:
        return "user"
    else:
        return "computer"

def play_game():
    print("=" * 40)
    print("   WELCOME TO ROCK - PAPER - SCISSORS")
    print("=" * 40)
    print("Rules: Rock beats Scissors, Scissors beats")
    print("Paper, and Paper beats Rock.\n")

    user_score = 0
    computer_score = 0
    round_number = 1

    while True:
        print(f"\n--- Round {round_number} ---")
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()

        print(f"\nYou chose:      {user_choice.capitalize()}")
        print(f"Computer chose: {computer_choice.capitalize()}")

        result = determine_winner(user_choice, computer_choice)

        if result == "tie":
            print("It's a TIE!")
        elif result == "user":
            print("You WIN this round! 🎉")
            user_score += 1
        else:
            print("Computer WINS this round! 💻")
            computer_score += 1

        print(f"\nScore -> You: {user_score}  |  Computer: {computer_score}")

        play_again = input("\nPlay another round? (y/n): ").strip().lower()
        if play_again != "y":
            break

        round_number += 1

    print("\n" + "=" * 40)
    print("           FINAL SCORE")
    print(f"   You: {user_score}   Computer: {computer_score}")
    if user_score > computer_score:
        print("   Overall Winner: YOU! 🏆")
    elif computer_score > user_score:
        print("   Overall Winner: COMPUTER 💻")
    else:
        print("   It's an overall TIE!")
    print("=" * 40)
    print("Thanks for playing!")

if __name__ == "__main__":
    play_game()
