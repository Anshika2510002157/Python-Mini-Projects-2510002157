import game_logic

def start_game():
    while True:
        print("\n--- STONE PAPER SCISSORS ---")
        print("1. Play a Round")
        print("2. Exit Game")
        
        choice = input("\nEnter your choice (1 or 2): ")

        if choice == "1":
            print("\nEnter: Stone, Paper, or Scissors")
            user_input = input("Your move: ")
            
            # This makes sure 'stone' or 'STONE' becomes 'Stone'
            user_input = user_input.capitalize()
            
            # Check if the input is valid before playing
            if user_input == "Stone" or user_input == "Paper" or user_input == "Scissors":
                game_logic.play_round(user_input)
            else:
                print("Invalid input! Please type Stone, Paper, or Scissors.")
        
        elif choice == "2":
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice, please select 1 or 2.")

# Start the program
start_game()