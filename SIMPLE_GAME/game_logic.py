import random

def play_round(user_choice):
    # List of options
    options = ["Stone", "Paper", "Scissors"]
    
    # Computer picks one randomly
    computer_choice = random.choice(options)
    
    print("Computer chose: " + computer_choice)
    print("You chose: " + user_choice)

    # Checking who won
    if user_choice == computer_choice:
        print("RESULT: It is a Tie!")
    
    # User winning conditions
    elif (user_choice == "Stone" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Stone") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        print("RESULT: Congratulations! You Win!")
    
    # If it's not a tie and you didn't win, the computer won
    else:
        print("RESULT: Computer Wins! Better luck next time.")