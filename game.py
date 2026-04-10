# create simple rock, paper, scissors game
# provide a welcome page and ask for the player's name
# get the users choice
# compare the two choices
# print the results
# ask the user if they want to play again
# say goodbye and end the game message
# use one function for the game logic

import random

def play_game():
    # Show greeting and ask the player name.
    print("Welcome to Rock, Paper, Scissors!")
    name = input("Please enter your name: ")
    print(f"Hello, {name}! Let's play!")

    # Valid moves for the game.
    choices = ["rock", "paper", "scissors"]

    # Ask for the player's move.
    user_choice = input("Please choose rock, paper, or scissors: ").lower()
    
    # Repeat until the player enters a valid move.
    while user_choice not in choices:
        print("Invalid choice. Please try again.")
        user_choice = input("Please choose rock, paper, or scissors: ").lower()

    # Computer picks a random move.
    computer_choice = random.choice(choices)
    print(f"The computer chose: {computer_choice}")

    # Decide the result of the round.
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        print(f"Congratulations, {name}! You win!")
    else:
        print(f"Sorry, {name}. You lose!")

    # Ask if the player wants another round.
    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again == "yes":
        play_game()
    else:
        print(f"Goodbye, {name}! Thanks for playing!")
if __name__ == "__main__":
    play_game()
    

